#!/usr/bin/env python3
"""Liệt kê câu ví dụ N5 dùng ngữ pháp chưa học tới ở bài Minna đó (dò theo mẫu chữ, có thể sót)."""
import json
import re

from build_n5 import SRC, UNITS, rows, vocabulary

# (bài Minna dạy mẫu, mẫu cần dò trong câu đã bỏ furigana)
RULES = [
    (4, r'(?<!あり)(?<!はじめ)(ます|ません|ました)|(?<!じゃ)ありません'),
    (4, r'ごろ|まで|から(?!、)'),
    (5, r'[へ]|電車で|バスで'),
    (6, r'を|ませんか|ましょう'),
    (7, r'もう |あげ|もらい'),
    (8, r'[いしきりろ]いです|くないです|な[町人所物花部建]|あまり|ですが'),
    (9, r'が 好き|が 嫌|上手|下手|分か|から、|全然'),
    (10, r'がいます|や '),
    (11, r'[一二三四五六七八九十]つ|[二三四五六七八九十]人|[一二三四五六七八九十]枚|だけ|ぐらい|くらい|ください'),
    (12, r'でした|かったです|くなかった|より|ほうが|どちらが|一番'),
    (13, r'(?<!冷)たい|欲し|ほし|に 行|にします|に します'),
    (14, r'[てで] ?ください|[てで] ?い(ます|る)|ましょうか|[っいしん][てで]、|(?<!はじめ)まして'),
    (15, r'[てで]もいい|いけません'),
    (16, r'てから|くて、|くて |で、'),
    (17, r'[かさたまらわ]ないで|なければ|なくて'),
    (18, r'る前に|る 前に|ことが でき|できます'),
    (19, r'ことが あり|たり|[くに] なりま|後で'),
    (21, r'と 思|でしょう|という'),
    (23, r'とき|押すと'),
    (25, r'たら|ても、|ながら'),
]


def plain(html):
    return re.sub(r'<[^>]+>', '', re.sub(r'<rt>.*?</rt>', '', html))


def violations():
    words = vocabulary()
    out = []
    for n in range(1, UNITS + 1):
        for w in words[n]:
            text = plain(w['example'])
            need = max((lesson for lesson, rx in RULES if re.search(rx, text)), default=1)
            if need > n:
                out.append((n, need, w['word'], text))
    return out


if __name__ == '__main__':
    found = violations()
    for n, need, word, text in found:
        print(f'{n}>{need} {word} {text}')
    print('vi phạm', len(found), '/ 674')
