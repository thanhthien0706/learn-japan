#!/usr/bin/env python3
"""Kiểm tra danh sách từ bổ sung N3 (scripts/n3/extra_wordlist.txt) bằng JMdict (JMdict_e.gz của EDRDG).

Chạy: python3 -I scripts/select_n3_extra.py /đường/dẫn/JMdict_e.gz
Giữ lại từ: có trong JMdict, chưa nằm trong danh sách OpenJLPT N5-N1 hay words.tsv, mọi chữ Hán thuộc 640 chữ N5-N3.
Ghi scripts/n3/extra_candidates.json gồm chủ đề, từ, cách đọc, nghĩa tiếng Anh để soạn phần tiếng Việt."""
import gzip
import json
import re
import sys
import xml.etree.ElementTree as ET

ROOT = __file__.rsplit('/scripts/', 1)[0]
HAN = re.compile(r'[\u4e00-\u9fff々]')


def load(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def main():
    known, kanji = set(), set()
    for lv in ('n5', 'n4', 'n3', 'n2', 'n1'):
        for v in load(f'{ROOT}/src/data/openjlpt/json/vocab/{lv}.json'):
            known.add(v['word']); known.update(v.get('other_forms', []))
            if not HAN.search(v['word']):
                known.add(v['reading'])
    for lv in ('n5', 'n4', 'n3'):
        kanji.update(k['character'] for k in load(f'{ROOT}/src/data/openjlpt/json/kanji/{lv}.json'))
        known.update(w['word'] for w in load(f'{ROOT}/src/data/{lv}/vocab.json'))
    known.update(line.split('|')[0] for line in open(f'{ROOT}/scripts/n3/words.tsv', encoding='utf-8'))

    index = {}
    root = ET.fromstring(gzip.open(sys.argv[1]).read())
    for e in root.iter('entry'):
        senses = e.findall('sense')
        gloss = [g.text for s in senses[:3] for g in s.findall('gloss')][:5]
        pos = sorted({p.text for s in senses for p in s.findall('pos')})[:2]
        for k in e.findall('k_ele'):
            word = k.findtext('keb')
            common = bool(k.findall('ke_pri'))
            for r in e.findall('r_ele'):
                if r.find('re_nokanji') is not None:
                    continue
                rs = [x.text for x in r.findall('re_restr')]
                if rs and word not in rs:
                    continue
                index.setdefault(word, []).append((not common, r.findtext('reb'), gloss, pos))
        if not e.findall('k_ele'):
            for r in e.findall('r_ele'):
                index.setdefault(r.findtext('reb'), []).append((not bool(r.findall('re_pri')), r.findtext('reb'), gloss, pos))

    seen = set(open(f'{ROOT}/scripts/n3/extra_drop.txt', encoding='utf-8').read().split())
    out, drop = [], {'đã có': [], 'kanji lạ': [], 'không có trong JMdict': []}
    for line in open(f'{ROOT}/scripts/n3/extra_wordlist.txt', encoding='utf-8'):
        if not line.strip():
            continue
        theme, *words = line.split()
        for w in words:
            if w in seen:
                continue
            seen.add(w)
            if w in known:
                drop['đã có'].append(w)
            elif any(HAN.match(c) and c not in kanji for c in w):
                drop['kanji lạ'].append(w)
            elif w not in index:
                drop['không có trong JMdict'].append(w)
            else:
                _, reading, gloss, pos = sorted(index[w], key=lambda x: x[0])[0]
                out.append({'theme': theme, 'word': w, 'reading': reading, 'gloss': gloss, 'pos': pos})
    for k, v in drop.items():
        print(k, len(v), ' '.join(v[:400]))
    print('còn lại', len(out))
    json.dump(out, open(f'{ROOT}/scripts/n3/extra_candidates.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)


main()
