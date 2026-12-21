#!/usr/bin/env python3
"""Liệt kê câu ví dụ N4 dùng ngữ pháp N4 chưa học tới ở bài Minna đó (dò theo mẫu chữ, có thể sót).

Ngữ pháp N5 (Minna 1–25) coi như đã học."""
import re

from build_course import UNITS, use, vocabulary
from check_n5_examples import plain

# (bài Minna dạy mẫu, mẫu cần dò trong câu đã bỏ furigana)
RULES = [
    (26, r'んです|ていただけ|てくれませんか|たらどう|たらいい'),
    (27, r'見え(る|ます|まし)|聞こえ|ことが ?でき|しか |読めます|話せ'),
    (29, r'てしま|でしまいまし'),
    (30, r'てあり|てある|ておき|ておく|かな。'),
    (31, r'(よう|ろう|もう|こう|そう)と思|つもり|予定です|ことにし|ことになり|までに'),
    (32, r'ほうが いい|でしょう|かもしれ'),
    (33, r'と 言っていま|と言っていま|なさい|と思'),
    (34, r'とおりに|[かがさたなばまら]ないで(?!ください)|ないといけ|なくちゃ|ほど.*(ない|ません)'),
    (35, r'(けれ|れ|え|け|せ)ば|なら[、 ]'),
    (36, r'ように'),
    (37, r'(ら|か|ま|さ|ば|わ|た|な)れ(ます|ました|て|る)(?!ない)'),
    (38, r'るのは|るのが|るのを'),
    (39, r'ので'),
    (40, r'かどうか|てみ(る|ます|て)|でみ(る|ます)'),
    (41, r'いただ(き|い)|くださいまし|てあげ|てくれ|てもら|でもら'),
    (42, r'ために|るのに'),
    (43, r'(り|し|き)そうです|てき(ます|まし)|ていき'),
    (44, r'すぎ|やすいです|にくいです'),
    (45, r'のに[、 ]|場合|たら|(?<!と)ても|けど'),
    (46, r'ところです|たばかり|はず|ばかり'),
    (47, r'そうです(?!ね)|ようです|みたい|らしい'),
    (48, r'させ|せて|てほしい'),
    (49, r'られました|お[^ 。]{1,4}になり'),
    (50, r'参り|でございま|お[^ 。]{1,4}(し|いた)ます'),
]


def violations():
    use('n4')
    words = vocabulary()
    out = []
    for n in range(1, UNITS + 1):
        for w in words[n]:
            text = plain(w['example'])
            need = max((lesson for lesson, rx in RULES if re.search(rx, text)), default=26)
            if need > n + 25:
                out.append((n + 25, need, w['word'], text))
    return out


if __name__ == '__main__':
    found = violations()
    for n, need, word, text in found:
        print(f'{n}>{need} {word} {text}')
    print('vi phạm', len(found), '/ 630')
