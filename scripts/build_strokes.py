#!/usr/bin/env python3
"""Trích thứ tự nét của các chữ web dùng tới từ KanjiVG (CC BY-SA 3.0, https://kanjivg.tagaini.net).

Tải file kanjivg-*.xml.gz ở https://github.com/KanjiVG/kanjivg/releases rồi chạy:
  python3 scripts/build_strokes.py <đường-dẫn-file.xml.gz>"""
import glob, gzip, json, os, re, sys
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Toàn bộ kana, cộng mọi chữ Hán xuất hiện trong dữ liệu các cấp
want = {chr(c) for c in range(0x3041, 0x3097)} | {chr(c) for c in range(0x30A1, 0x30FB)} | {'ー', '々'}
for f in glob.glob(ROOT + '/src/data/**/*.json', recursive=True):
    want |= set(re.findall(r'[\u4e00-\u9fff]', open(f, encoding='utf-8').read()))

out = {}
for k in ET.fromstring(gzip.open(sys.argv[1]).read()).iter('kanji'):
    char = chr(int(k.get('id').split('_')[-1], 16))
    if char in want:
        out[char] = [p.get('d') for p in k.iter('path')]  # thứ tự trong file là thứ tự viết

with open(ROOT + '/public/strokes.json', 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, separators=(',', ':'), sort_keys=True)
print('chữ', len(out), '· thiếu', ''.join(sorted(want - set(out))))
