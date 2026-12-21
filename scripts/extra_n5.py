"""Ghép nội dung N5 soạn bổ sung (bài tập Minna, đề thi thử đầy đủ, từ còn thiếu) vào dữ liệu."""
import hashlib
import html
import re

from extra_kanji_n4 import reading, ruby, surface
from extra_n5_minna import EXERCISES
from extra_n5_mock import EXTRA_WORDS, MOCKS

NOTE = 'Nội dung do trợ lý soạn bổ sung (không lấy từ trang gốc), hãy đối chiếu sách nếu thấy nghi ngờ.'


def _ja(spec):
    return re.sub(r'_([^_]+)_', r'<u>\1</u>', ruby(html.escape(spec, quote=False)))


def _mix(seed, items):
    """Trộn cố định theo nội dung: build lại không đổi thứ tự."""
    return sorted(items, key=lambda x: hashlib.md5((seed + x).encode()).hexdigest())


def _quiz(lid, q, correct, options, explain, context=False):
    opts = [{'html': f'<span lang="ja">{_ja(o)}</span>', 'correct': o == correct} for o in options]
    block = {'t': 'quiz', 'id': hashlib.md5((lid + q + correct).encode()).hexdigest()[:12],
             'q': q, 'options': opts, 'explain': explain}
    if context:  # cần đoạn văn đi kèm, không đưa vào ôn tập rời
        block['context'] = True
    return block


def _line(lid, line, context=False):
    if line.startswith('★'):
        head, parts, tail, vi = [x.strip() for x in line[1:].split('|')]
        frags = parts.split(' / ')
        assert len(frags) == 4 == len(set(frags)), (lid, line)
        q = f'<span lang="ja">{_ja(head)} ＿＿ ＿＿ <u>★</u> ＿＿ {_ja(tail)}</span>'
        full = ' '.join(surface(x) for x in (head, *frags, tail))
        return _quiz(lid, q, frags[2], _mix(line, frags), f'Câu đúng: {full} — {vi}', context)
    q, choices, explain = [x.strip() for x in line.split(' | ')]
    opts = choices.split(' / ')
    assert len(opts) == len(set(opts)) >= 3, (lid, line)
    return _quiz(lid, f'<span lang="ja">{_ja(q)}</span>', opts[0], _mix(line, opts), ruby(explain), context)


def _quizzes(lid, text, context=False):
    return [_line(lid, x.strip(), context) for x in text.strip().split('\n')]


def _html(h):
    return {'t': 'html', 'html': h}


def add_exercises(lessons):
    for n, text in EXERCISES.items():
        lesson = lessons[n]
        lesson['blocks'] += [_html(f'<section><h2>Bài tập</h2><p>{NOTE} Câu có ★: chọn mảnh đứng ở vị trí ★.</p></section>'),
                             *_quizzes(lesson['id'], text)]


def mock_lessons():
    out = []
    for n, m in enumerate(MOCKS, 1):
        lid = f'jlpt-n5__de-thi-thu-n5-day-du-so-{n}'
        blocks = [_html(f'<p>{NOTE} Đây không phải đề chính thức. Phần nghe dùng lại audio của các đề luyện nghe.</p>')]

        def section(title, text, context=False):
            blocks.append(_html(f'<h3>{title}</h3>'))
            blocks.extend(_quizzes(lid, text, context))

        blocks.append({'t': 'section', 'title': 'Từ vựng (文字・語彙)', 'minutes': 20, 'score': 'lang'})
        section('Mondai 1: Cách đọc của từ gạch chân', m['kanji'])
        section('Mondai 2: Cách viết của từ gạch chân', m['viet'])
        section('Mondai 3: Chọn từ điền vào chỗ trống', m['tu'])
        section('Mondai 4: Chọn câu gần nghĩa nhất', m['nghia'])
        blocks.append({'t': 'section', 'title': 'Ngữ pháp và Đọc hiểu (文法・読解)', 'minutes': 40, 'score': 'lang'})
        section('Mondai 1: Chọn dạng ngữ pháp', m['np'])
        section('Mondai 2: Sắp xếp câu (chọn mảnh ở vị trí ★)', m['sao'])
        passage, questions = m['doan']
        blocks.append(_html(f'<h3>Mondai 3: Điền vào đoạn văn</h3><p lang="ja">{_ja(passage)}</p>'))
        blocks.extend(_quizzes(lid, questions, True))
        blocks.append(_html('<h3>Mondai 4–6: Đọc hiểu</h3>'))
        for text, qs in m['doc']:
            blocks.append(_html(f'<div lang="ja">{ruby(text)}</div>'))
            blocks.extend(_quizzes(lid, qs, True))
        count = sum(b['t'] == 'quiz' for b in blocks)
        assert count == 43, (lid, count)
        out.append({'id': lid, 'blocks': blocks})
    return out


def add_words(lessons, words):
    by_id = {l['id']: l for l in lessons}
    added = {}
    for lid, spec, hanviet, meaning, example, vi in EXTRA_WORDS:
        added.setdefault(lid, []).append({'jp': ruby(spec), 'word': surface(spec), 'reading': reading(spec), 'hanviet': hanviet,
                                          'tags': [], 'meaning': meaning, 'example': ruby(example), 'exampleVi': vi, 'note': ''})
    for lid, items in added.items():
        by_id[lid]['blocks'] += [_html('<h2>Từ bổ sung</h2>'), {'t': 'words', 'items': items}]
        words += [dict(w, lesson=lid) for w in items]
