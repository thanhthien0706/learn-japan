#!/usr/bin/env python3
"""Kiểm tra scripts/n3/extra_words.tsv: đủ cột, cách đọc khớp JMdict (extra_candidates.json), câu ví dụ có furigana
cho mọi chữ Hán và chỉ dùng 640 chữ N5-N3."""
import json
import re
import sys

ROOT = __file__.rsplit('/scripts/', 1)[0]
HAN = re.compile(r'[\u4e00-\u9fff々]')


def main():
    kanji = set()
    for lv in ('n5', 'n4', 'n3'):
        kanji.update(k['character'] for k in json.load(open(f'{ROOT}/src/data/openjlpt/json/kanji/{lv}.json', encoding='utf-8')))
    cand = {c['word']: c for c in json.load(open(f'{ROOT}/scripts/n3/extra_candidates.json', encoding='utf-8'))}
    seen, problems = set(), 0
    for n, line in enumerate(open(f'{ROOT}/scripts/n3/extra_words.tsv', encoding='utf-8'), 1):
        p = line.rstrip('\n').split('|')
        if len(p) != 6:
            print(n, 'sai số cột', p[0]); problems += 1; continue
        word, reading, theme, meaning, example, vi = p
        if word in seen:
            print(n, 'trùng', word); problems += 1
        seen.add(word)
        c = cand.get(word)
        if not c:
            print(n, 'không có trong ứng viên', word); problems += 1
        elif c['reading'] != reading:
            print(n, 'cách đọc khác JMdict', word, reading, c['reading']); problems += 1
        elif c['theme'] != theme:
            print(n, 'chủ đề khác', word, theme, c['theme']); problems += 1
        bare = re.sub(r'([一-龯々]+)\[[^\]]+\]', '', example)
        if HAN.search(bare):
            print(n, 'chữ Hán thiếu furigana', word, HAN.findall(bare)); problems += 1
        odd = {ch for ch in example if HAN.match(ch) and ch not in kanji}
        if odd:
            print(n, 'chữ chưa học trong ví dụ', word, ''.join(odd)); problems += 1
        if re.search(r'[a-zA-Z]', example) or not meaning or not vi:
            print(n, 'thiếu nghĩa/ví dụ lạ', word); problems += 1
    print('dòng', len(seen), 'lỗi', problems)


main()
