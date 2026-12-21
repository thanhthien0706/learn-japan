#!/usr/bin/env python3
"""Đối chiếu dữ liệu đã chuyển với tài liệu gốc: số câu hỏi, bài nghe và từng đoạn chữ."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_data as b
from dom import N, load

def strings(v):
    if isinstance(v, str): yield v
    elif isinstance(v, dict):
        for x in v.values(): yield from strings(x)
    elif isinstance(v, list):
        for x in v: yield from strings(x)

norm = lambda s: re.sub(r'\W+', '', re.sub(r'<rt>.*?</rt>|<[^>]+>', '', s))
import html as H
problems, lost_total, total = [], 0, 0
for m in json.load(open(os.path.join(b.OUT, 'index.json'))):
    pid = m['id']
    if pid.startswith('minna-'): continue
    if not os.path.exists(os.path.join(b.SRC, 'trang', pid + '.html')): continue  # bài soạn bổ sung
    root = load(os.path.join(b.SRC, 'trang', pid + '.html'))
    main = root.one(cls='entry-content') or root
    data = json.load(open(os.path.join(b.OUT, 'lessons', pid + '.json')))
    blob = norm(H.unescape(''.join(strings(data))))
    for cls, t in (('nhf-quiz-card', 'quiz'), ('nfls-box', 'listen')):
        src, got = len(main.all(cls=cls)), sum(x['t'] == t for x in data['blocks'])
        if src != got: problems.append((pid, t, src, got))
    lost = []
    page = b.Page(pid, set(x[:-5] for x in os.listdir(os.path.join(b.SRC, 'trang'))) - b.SKIP)
    def walk(n):
        global total
        for k in n.c:
            if isinstance(k, str):
                s = norm(k)
                if len(s) > 6 and k.strip() not in ('Cách viết', 'Tạm dịch:', 'Hay nhầm', 'Xem script (lời thoại và dịch nghĩa)'):
                    total += 1
                    if s not in blob: lost.append(k.strip()[:60])
            elif k.tag not in b.DROP_TAGS | {'button', 'rt'} and not b.dropped(k) and not (k.tag in ('p', 'li') and page.only_dead_links(k)):
                walk(k)
    walk(main)
    lost_total += len(lost)
    if lost: problems.append((pid, len(lost), lost[:3]))
for p in problems: print(p)
print(f'đoạn chữ: {total}, thiếu: {lost_total}')
