"""Chỉ giữ từ vựng và kanji có trong OpenJLPT (src/data/openjlpt), tính chung cả N5–N1.

Muốn khôi phục các mục đã loại: bỏ lời gọi only_openjlpt.apply trong build_data.py rồi build lại."""
import json
import os
import re

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src/data/openjlpt/json')
LEVELS = ('n5', 'n4', 'n3', 'n2', 'n1')
HAN = re.compile('[一-龯々]')
MASU = dict(zip('うくぐすつぬぶむる', 'いきぎしちにびみり'))


def _hira(s):
    return ''.join(chr(ord(c) - 0x60) if 'ァ' <= c <= 'ヶ' else c for c in s)


def _clean(s):
    return _hira(re.sub(r'[（(].*?[)）]|[～〜…・。、？！\s　]', '', s))


def _variants(s):
    """Các dạng của một từ trong khoá: bỏ する, な, です…, tiền tố お/ご."""
    s = _clean(s)
    out = {s}
    for suffix in ('します', 'する', 'です', 'な', 'の', 'に', 'と'):
        if s.endswith(suffix) and len(s) > len(suffix) + 1:
            out.add(s[:-len(suffix)])
    out |= {x[1:] for x in out if x[:1] in ('お', 'ご') and len(x) > 2}
    return out


def _masu(word, pos):
    p = ' '.join(pos)
    if word.endswith('する'):
        return {word[:-2] + 'します'}
    if 'v1' in p and word.endswith('る'):
        return {word[:-1] + 'ます'}
    if re.search(r'\bv5', p) and word[-1:] in MASU:
        return {word[:-1] + MASU[word[-1]] + 'ます'} | ({word[:-1] + 'います'} if word.endswith('る') else set())
    return set()


def _load():
    forms, readings, chars = set(), {}, set()
    for level in LEVELS:
        with open(os.path.join(DATA, 'vocab', level + '.json'), encoding='utf-8') as f:
            for v in json.load(f):
                spell = [v['word'], *v.get('other_forms', [])]
                reads = [v['reading'], *v.get('other_readings', [])]
                for x in spell + reads:
                    x = _clean(x)
                    forms.add(x)
                    forms |= _masu(x, v.get('pos', []))
                for r in reads:
                    readings.setdefault(_clean(r), set()).update(spell)
        with open(os.path.join(DATA, 'kanji', level + '.json'), encoding='utf-8') as f:
            chars |= {k['character'] for k in json.load(f)}
    return forms, readings, chars


FORMS, READINGS, CHARS = _load()


def has_word(w):
    for part in re.split(r'[/／]', w['word']):
        if _variants(part) & FORMS:
            return True
    # cùng cách đọc và chữ Hán không mâu thuẫn, chỉ khác phần viết bằng kana (子ども / 子供, 鞄 / かばん)
    ruby = re.sub(r'<[^>]+>', '', re.sub(r'<ruby>.*?<rt>(.*?)</rt></ruby>', r'\1', w.get('jp', '')))
    mine = set(HAN.findall(w['word']))
    for part in re.split(r'[/／]', w.get('reading', '')) + [ruby]:
        for r in _variants(part):
            for spelled in READINGS.get(r, ()):
                theirs = set(HAN.findall(spelled))
                if not theirs or not mine or mine <= theirs or theirs <= mine:
                    return True
    return False


def apply(lessons, words, kanji):
    """Loại mục ngoài bộ khỏi mọi bài; trả về (words, kanji) đã lọc."""
    for lesson in lessons:
        blocks = []
        for b in lesson['blocks']:
            if b['t'] in ('words', 'kanji'):
                keep = [x for x in b['items'] if (has_word(x) if b['t'] == 'words' else x['char'] in CHARS)]
                if not keep:
                    # bỏ luôn tiêu đề "Từ bổ sung" đứng ngay trước danh sách rỗng
                    if blocks and blocks[-1]['t'] == 'html' and blocks[-1]['html'].startswith('<h2>Từ bổ sung</h2>'):
                        blocks.pop()
                    continue
                b = dict(b, items=keep)
            blocks.append(b)
        lesson['blocks'] = blocks
    return [w for w in words if has_word(w)], [k for k in kanji if k['char'] in CHARS]
