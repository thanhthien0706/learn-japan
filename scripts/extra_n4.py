"""Ghép đề thi thử đầy đủ N5 và N4: phần chữ soạn sẵn, phần nghe lấy câu của đề nghe 2–9 cùng cấp."""
from extra_kanji_n4 import ruby
from extra_n4_mock import MOCKS
from extra_n5 import NOTE, _html, _ja, _quizzes

# cấp: (số câu mỗi mondai của phần nghe, số phút phần nghe, số câu phần chữ)
EXAMS = {'n5': ((7, 6, 5, 6), 30, 43), 'n4': ((8, 7, 5, 8), 35, 57)}
SETS = ((2, 3, 4), (5, 6, 7), (8, 9))        # đề nghe dành cho từng đề thi
LISTEN_TITLES = ('課題理解 (hiểu việc cần làm)', 'ポイント理解 (hiểu ý chính)', '発話表現 (nói theo tình huống)', '即時応答 (đáp ngay)')


def _listening(level, lessons, need_by_mondai):
    """Chia câu nghe cho 3 đề, không câu nào dùng lại."""
    by_id = {l['id']: l for l in lessons}

    def items(n):
        blocks = by_id[f'jlpt-{level}__luyen-nghe__de-so-{n}']['blocks']
        pairs = [(b, blocks[i + 1]) for i, b in enumerate(blocks) if b['t'] == 'listen']
        assert len(pairs) == 12 and all(q['t'] == 'quiz' for _, q in pairs), n
        return pairs

    mocks, spare = [[] for _ in SETS], [[] for _ in need_by_mondai]
    for i, sets in enumerate(SETS):
        for m, need in enumerate(need_by_mondai):
            pool = [p for n in sets for p in items(n)[m * 3:m * 3 + 3]]
            mocks[i].append(pool[:need])
            spare[m] += pool[need:]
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


def mock_lessons(level, lessons, papers):
    """Nối phần nghe có bấm giờ vào phần chữ của từng đề."""
    need, minutes, questions = EXAMS[level]
    out = []
    for n, (paper, listening) in enumerate(zip(papers, _listening(level, lessons, need)), 1):
        lid, blocks = paper['id'], paper['blocks']
        blocks.append(_section('Nghe hiểu (聴解)', minutes, 'listen'))
        num = 0
        for k, pairs in enumerate(listening):
            blocks.append(_html(f'<h3>Mondai {k + 1}: {LISTEN_TITLES[k]}</h3>'))
            for listen, quiz in pairs:
                num += 1
                blocks += [dict(listen, title=f'Câu {num}/{sum(need)}'), quiz]
        text = sum(b['t'] == 'quiz' for b in blocks) - num
        assert (text, num) == (questions, sum(need)), (lid, text, num)
        out.append({'id': lid, 'title': f'Đề thi thử {level.upper()} đầy đủ số {n}: {text} câu chữ, {num} câu nghe',
                    'category': 'mock', 'blocks': blocks})
    return out
