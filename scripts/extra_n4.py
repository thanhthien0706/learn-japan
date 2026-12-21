"""Ghép đề thi thử đầy đủ N5, N4, N3: phần chữ soạn sẵn, phần nghe lấy câu của các đề nghe cùng cấp."""
import hashlib

from extra_kanji_n4 import ruby
from extra_n3_mock import MOCKS as N3_MOCKS, QUICK
from extra_n4_mock import MOCKS
from extra_n5 import NOTE, _html, _ja, _mix, _quizzes
from extra_work import _render, _ja as _ruby_ja

# cấp: (số câu mỗi mondai của phần nghe, số phút phần nghe, số câu phần chữ)
EXAMS = {'n5': ((7, 6, 5, 6), 30, 43), 'n4': ((8, 7, 5, 8), 35, 57), 'n3': ((6, 6, 3, 4, 9), 40, 74)}
SETS = ((2, 3, 4), (5, 6, 7), (8, 9))        # đề nghe dành cho từng đề thi
LEVEL_SETS = {'n3': ((1, 2), (3, 4), (5, 6))}
LISTEN_TITLES = ('課題理解 (hiểu việc cần làm)', 'ポイント理解 (hiểu ý chính)', '発話表現 (nói theo tình huống)', '即時応答 (đáp ngay)')
_N3_TITLES = (*LISTEN_TITLES[:2], '概要理解 (hiểu khái quát)', *LISTEN_TITLES[2:])
LEVEL_TITLES = {'n3': _N3_TITLES}


def _listening(level, lessons, need_by_mondai, extra=()):
    """Chia câu nghe cho 3 đề, không câu nào dùng lại. extra: câu soạn thêm cho mondai cuối."""
    sets_by_mock = LEVEL_SETS.get(level, SETS)
    by_id = {l['id']: l for l in lessons}

    def items(n):
        blocks = by_id[f'jlpt-{level}__luyen-nghe__de-so-{n}']['blocks']
        pairs = [(b, blocks[i + 1]) for i, b in enumerate(blocks) if b['t'] == 'listen']
        assert len(pairs) == 3 * len(need_by_mondai) and all(q['t'] == 'quiz' for _, q in pairs), n
        return pairs

    mocks, spare = [[] for _ in sets_by_mock], [[] for _ in need_by_mondai]
    for i, sets in enumerate(sets_by_mock):
        for m, need in enumerate(need_by_mondai):
            pool = [p for n in sets for p in items(n)[m * 3:m * 3 + 3]]
            mocks[i].append(pool[:need])
            spare[m] += pool[need:]
    spare[-1] += extra
    for chosen in mocks:  # đề cuối ít câu hơn: bù bằng câu thừa của các đề trước
        for m, need in enumerate(need_by_mondai):
            while len(chosen[m]) < need:
                chosen[m].append(spare[m].pop(0))
    return mocks


def _section(title, minutes, score):
    return {'t': 'section', 'title': title, 'minutes': minutes, 'score': score}


def text_mocks():
    """Phần chữ của 3 đề N4."""
    out = []
    for n, m in enumerate(MOCKS, 1):
        lid = f'jlpt-n4__de-thi-thu-n4-day-du-so-{n}'
        blocks = [_html(f'<p>{NOTE} Đây không phải đề chính thức. Phần nghe dùng lại audio của các đề luyện nghe.</p>')]

        def part(title, text, context=False):
            blocks.append(_html(f'<h3>{title}</h3>'))
            blocks.extend(_quizzes(lid, text, context))

        blocks.append(_section('Từ vựng (文字・語彙)', 25, 'lang'))
        part('Mondai 1: Cách đọc của từ gạch chân', m['kanji'])
        part('Mondai 2: Cách viết của từ gạch chân', m['viet'])
        part('Mondai 3: Chọn từ điền vào chỗ trống', m['tu'])
        part('Mondai 4: Chọn câu gần nghĩa nhất', m['nghia'])
        part('Mondai 5: Chọn câu dùng từ đúng', m['youhou'])
        blocks.append(_section('Ngữ pháp và Đọc hiểu (文法・読解)', 55, 'lang'))
        part('Mondai 1: Chọn dạng ngữ pháp', m['np'])
        part('Mondai 2: Sắp xếp câu (chọn mảnh ở vị trí ★)', m['sao'])
        passage, questions = m['doan']
        blocks.append(_html(f'<h3>Mondai 3: Điền vào đoạn văn</h3><p lang="ja">{_ja(passage)}</p>'))
        blocks.extend(_quizzes(lid, questions, True))
        titles = ['Mondai 4: Đoạn ngắn'] * 3 + ['Mondai 5: Đoạn vừa', 'Mondai 6: Tìm thông tin']
        assert len(m['doc']) == len(titles), lid
        for k, (title, (text, qs)) in enumerate(zip(titles, m['doc'])):
            head = '' if k and titles[k - 1] == title else f'<h3>{title}</h3>'
            blocks.append(_html(f'{head}<div lang="ja">{ruby(text)}</div>'))
            blocks.extend(_quizzes(lid, qs, True))
        out.append({'id': lid, 'blocks': blocks})
    return out


def mock_lessons(level, lessons, papers, extra=()):
    """Nối phần nghe có bấm giờ vào phần chữ của từng đề."""
    need, minutes, questions = EXAMS[level]
    out = []
    for n, (paper, listening) in enumerate(zip(papers, _listening(level, lessons, need, extra)), 1):
        lid, blocks = paper['id'], paper['blocks']
        blocks.append(_section('Nghe hiểu (聴解)', minutes, 'listen'))
        num = 0
        for k, pairs in enumerate(listening):
            blocks.append(_html(f'<h3>Mondai {k + 1}: {LEVEL_TITLES.get(level, LISTEN_TITLES)[k]}</h3>'))
            for listen, quiz in pairs:
                num += 1
                blocks += [dict(listen, title=f'Câu {num}/{sum(need)}'), quiz]
        text = sum(b['t'] == 'quiz' for b in blocks) - num
        assert (text, num) == (questions, sum(need)), (lid, text, num)
        out.append({'id': lid, 'title': f'Đề thi thử {level.upper()} đầy đủ số {n}: {text} câu chữ, {num} câu nghe',
                    'category': 'mock', 'blocks': blocks})
    return out


def text_mocks_n3():
    """Phần chữ của 3 đề N3. Câu đọc hiểu mang score='read' vì JLPT N3 tính điểm Đọc riêng."""
    out = []
    for n, m in enumerate(N3_MOCKS, 1):
        lid = f'jlpt-n3__de-thi-thu-n3-day-du-so-{n}'
        blocks = [_html(f'<p>{NOTE} Đây không phải đề chính thức. Phần nghe dùng lại audio của các đề luyện nghe, '
                        'thêm vài câu 即時応答 soạn bổ sung đọc bằng giọng máy.</p>')]

        def part(title, text):
            blocks.append(_html(f'<h3>{title}</h3>'))
            blocks.extend(_quizzes(lid, text))

        blocks.append(_section('Từ vựng (文字・語彙)', 30, 'lang'))
        part('Mondai 1: Cách đọc của từ gạch chân', m['kanji'])
        part('Mondai 2: Cách viết của từ gạch chân', m['viet'])
        part('Mondai 3: Chọn từ điền vào chỗ trống', m['tu'])
        part('Mondai 4: Chọn câu gần nghĩa nhất', m['nghia'])
        part('Mondai 5: Chọn câu dùng từ đúng', m['youhou'])
        blocks.append(_section('Ngữ pháp và Đọc hiểu (文法・読解)', 70, 'lang'))
        part('Mondai 1: Chọn dạng ngữ pháp', m['np'])
        part('Mondai 2: Sắp xếp câu (chọn mảnh ở vị trí ★)', m['sao'])
        passage, questions = m['doan']
        blocks.append(_html(f'<h3>Mondai 3: Điền vào đoạn văn</h3><p lang="ja">{_ja(passage)}</p>'))
        blocks.extend(_quizzes(lid, questions, True))
        titles = ['Mondai 4: Đoạn ngắn'] * 4 + ['Mondai 5: Đoạn vừa'] * 2 + ['Mondai 6: Đoạn dài', 'Mondai 7: Tìm thông tin']
        assert len(m['doc']) == len(titles), lid
        for k, (title, (text, qs)) in enumerate(zip(titles, m['doc'])):
            head = '' if k and titles[k - 1] == title else f'<h3>{title}</h3>'
            blocks.append(_html(f'{head}<div lang="ja">{ruby(text)}</div>'))
            blocks.extend(dict(q, score='read') for q in _quizzes(lid, qs, True))
        out.append({'id': lid, 'blocks': blocks})
    return out


def quick_pairs():
    """Câu 即時応答 soạn thêm, cùng dạng (bài nghe, câu hỏi) như đề nghe gốc."""
    out = []
    for prompt, right, wrong1, wrong2, meaning, why in QUICK:
        options = _mix(prompt, [right, wrong1, wrong2])
        audio = _render('n3', [('say', '田中', prompt)] + [('say', '私', f'{i}。{o}') for i, o in enumerate(options, 1)])
        listen = {'t': 'listen', 'title': '', 'audio': audio, 'image': None, 'situation': '', 'vi': [meaning],
                  'lines': [f'<strong>男：</strong>{_ruby_ja(prompt)}'] + [f'<strong>女：</strong>{i}．{_ruby_ja(o)}' for i, o in enumerate(options, 1)]}
        quiz = {'t': 'quiz', 'id': hashlib.md5(('quick' + prompt).encode()).hexdigest()[:12], 'q': _ruby_ja(prompt), 'explain': why,
                'options': [{'html': f'<span lang="ja">{_ruby_ja(o)}</span>', 'correct': o == right} for o in options]}
        out.append((listen, quiz))
    return out
