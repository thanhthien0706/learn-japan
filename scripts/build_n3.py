#!/usr/bin/env python3
"""Dựng khoá N3 (từ vựng, kanji, ngữ pháp, lộ trình) từ OpenJLPT + phần tiếng Việt trong scripts/n3/.

Chạy: python3 scripts/build_n3.py (chạy lại nhiều lần được).
Bài đọc, nghe, công sở, đề thi và bài ngữ pháp giữ nguyên, chỉ 16 bài chặng được thêm bảng mẫu câu.
Khác N5/N4: N3 không theo số bài Minna nên từ vựng chia theo chủ đề và lộ trình được xếp lại."""
import math
import os
import re
import shutil

import build_course as bc
from build_course import ROOT, HAN, MARK, load, write, ruby, word_ruby, order, quiz

bc.LEVELS['n3'] = (1, '')
bc.use('n3')
SRC, OUT = bc.SRC, bc.OUT
JLPT = ROOT + '/src/data/openjlpt/json/'

PER_LESSON = 25
EXTRA_TAG = 'Từ bổ sung (ngoài danh sách OpenJLPT)'
# thứ tự xoay vòng chủ đề: đời sống và công việc trước, xã hội - chính trị sau
THEMES = {
    'I': 'thời gian, tần suất', 'C': 'con người, quan hệ', 'A': 'công việc, công ty', 'F': 'nhà cửa, sinh hoạt',
    'G': 'ăn uống', 'E': 'cơ thể, sức khoẻ', 'D': 'cảm xúc, tính cách', 'M': 'giao thông, địa điểm',
    'P': 'giao tiếp, văn hoá, giải trí', 'J': 'phó từ, liên từ', 'K': 'tính từ, miêu tả', 'L': 'động từ hành động',
    'H': 'thiên nhiên, thời tiết', 'O': 'giáo dục, khoa học', 'B': 'kinh tế, mua bán', 'N': 'xã hội, pháp luật',
}
STAGES = ['Thời gian và thời điểm', 'Tần suất và sự thay đổi', 'Nguyên nhân và kết quả',
          'Quyết định, quy định và nguyện vọng', 'Suy đoán và phán đoán', 'Mức độ và so sánh', 'Nhấn mạnh và bổ sung',
          'Đối lập, nhượng bộ và thay thế', 'Điều kiện, giả định và tiếc nuối', 'Khuynh hướng và trạng thái (1/2)',
          'Khuynh hướng và trạng thái (2/2)', 'Khuyên nhủ, nghĩa vụ (1/2)', 'Khuyên nhủ, nghĩa vụ (2/2)',
          'Trợ từ phức (1/2)', 'Trợ từ phức (2/2)', 'Văn nói và truyền đạt']
# âm Hán Việt theo từ, khi chữ đọc khác âm mặc định
HANVIET = {
    '社長': 'XÃ TRƯỞNG', '部長': 'BỘ TRƯỞNG', '課長': 'KHOÁ TRƯỞNG', '校長': 'HIỆU TRƯỞNG', '議長': 'NGHỊ TRƯỞNG',
    '首相': 'THỦ TƯỚNG', '容易': 'DUNG DỊ', '調子': 'ĐIỆU TỬ', '順調': 'THUẬN ĐIỆU', '強調': 'CƯỜNG ĐIỆU', '更に': 'CÁNH',
}
# từ ví dụ cho các chữ không xuất hiện trong danh sách từ N5-N3
EXTRA_WORDS = {
    '側': ('右側', 'みぎがわ', 'bên phải'), '良': ('改良', 'かいりょう', 'cải tiến'), '浮': ('浮く', 'うく', 'nổi'),
    '杯': ('一杯', 'いっぱい', 'một cốc, một chén'), '幾': ('幾つ', 'いくつ', 'bao nhiêu'),
}
OUTDATED = ('jlpt-n3__thu-thach-60-ngay', 'lo-trinh-on-n3-6-thang-thi-thang-7-2027')
REPLACED = re.compile(r'(tu-vung-n3__|tu-n3__|kanji-n3__)')
MINUTES = {'vocab': 30, 'grammar': 20, 'kanji': 20, 'reading': 15, 'listening': 20, 'mock': 25, 'guide': 10, 'work': 20}


def hanviet_table():
    """Chữ -> âm Hán Việt, gom từ danh sách kanji N5-N3 và hai tệp bổ sung."""
    table = {}
    with open(SRC + 'hanviet.txt', encoding='utf-8') as f:
        table.update({t[0]: t[1:] for t in f.read().split()})
    with open(SRC + 'kanji.tsv', encoding='utf-8') as f:
        new = {e.split(' ', 2)[0]: e.split(' ', 2)[1:] for e in f.read().strip().split(';') if e}
    table.update({c: v[0] for c, v in new.items()})
    for path in (ROOT + '/scripts/n5/kanji.json', ROOT + '/scripts/n4/kanji.json', SRC + 'kanji.goc.json'):
        table.update({k['char']: k['hanviet'] for k in load(path)})
    return {c: re.split(r'[,/(]', v)[0].strip().upper() for c, v in table.items()}, new


def hanviet_of(word, table, missing):
    if word in HANVIET:
        return HANVIET[word]
    out = []
    for c in word:
        if c == '々' and out:
            out.append(out[-1])
        elif HAN.match(c):
            if c not in table:
                missing.add(c)
            out.append(table.get(c, ''))
    return ' '.join(out)


def vocabulary(table):
    source = load(JLPT + 'vocab/n3.json')
    mine = {r[0]: r[1:] for r in bc.rows('words.tsv')}
    themes, missing = {t: [] for t in THEMES}, set()
    for v in source:
        word, reading = v['word'], v['reading']
        assert word in mine, ('thiếu tiếng Việt trong words.tsv', word)
        theme, meaning, example, vi = mine[word]
        themes[theme].append({'jp': word_ruby(word, reading), 'word': word, 'reading': reading,
                              'hanviet': hanviet_of(word, table, missing), 'tags': [], 'meaning': meaning,
                              'example': ruby(example), 'exampleVi': vi, 'note': ''})
    # từ bổ sung ngoài danh sách OpenJLPT (scripts/n3/extra_words.tsv, chọn bằng scripts/select_n3_extra.py)
    listed = {v['word'] for v in source}
    for word, reading, theme, meaning, example, vi in bc.rows('extra_words.tsv'):
        assert word not in listed, ('từ bổ sung trùng danh sách OpenJLPT', word)
        themes[theme].append({'jp': word_ruby(word, reading), 'word': word, 'reading': reading,
                              'hanviet': hanviet_of(word, table, missing), 'tags': [EXTRA_TAG], 'meaning': meaning,
                              'example': ruby(example), 'exampleVi': vi, 'note': ''})
    assert not missing, ('thiếu Hán Việt', ''.join(sorted(missing)))
    return themes


def vocab_lessons(themes):
    """Cắt mỗi chủ đề thành phần ~25 từ rồi xếp xoay vòng."""
    parts = {}
    for t, items in themes.items():
        n = math.ceil(len(items) / PER_LESSON)
        parts[t] = [items[len(items) * i // n:len(items) * (i + 1) // n] for i in range(n)]
    queue = [(t, i) for i in range(max(map(len, parts.values()))) for t in THEMES if i < len(parts[t])]
    out = []
    for number, (t, i) in enumerate(queue, 1):
        lid, items = f'tu-n3__bai-{number}', parts[t][i]
        quizzes = []
        for w in order(lid, [x['word'] for x in items])[:5]:
            item = next(x for x in items if x['word'] == w)
            wrong = order(lid + w, sorted({x['meaning'] for x in items} - {item['meaning']}))[:3]
            quizzes.append(quiz(lid, f'<span lang="ja">{item["jp"]}</span> nghĩa là gì?', item['meaning'], wrong,
                                f'{item["jp"]}: {item["meaning"]}'))
        title = f'Từ vựng N3 · bài {number}: {THEMES[t]} ({len(items)} từ)'
        out.append(({'id': lid, 'title': title, 'category': 'vocab',
                     'blocks': [{'t': 'words', 'items': items}, *quizzes]}, THEMES[t]))
    return out


def kanji_lessons(count, words, new):
    """Kanji xếp theo bài từ vựng đầu tiên dùng nó, chia đều cho số ngày học."""
    source = load(JLPT + 'kanji/n3.json')
    old = {k['char']: k for k in load(SRC + 'kanji.goc.json')}
    lower = [w for level in ('n4', 'n5') for w in load(f'{ROOT}/src/data/{level}/vocab.json')]
    items, lonely = [], []
    for k in source:
        c = k['character']
        if c in old:
            items.append(dict(old[c]))
            continue
        hanviet, meaning = new[c]
        found = [w for w in [*words, *lower] if c in w['word']][:3]
        if not found and c in EXTRA_WORDS:
            word, reading, gloss = EXTRA_WORDS[c]
            found = [{'jp': word_ruby(word, reading), 'meaning': gloss}]
        if not found:
            lonely.append(c)
        items.append({'char': c, 'strokes': f'{k["strokes"]} nét', 'hanviet': hanviet, 'meaning': meaning,
                      'on': k['onyomi'], 'kun': [x.replace('.', '').strip('-') for x in k['kunyomi']],
                      'words': [{'jp': w['jp'], 'meaning': w['meaning']} for w in found], 'notes': {}})
    first = {k['char']: next((i for i, w in enumerate(words) if k['char'] in w['word']), len(words)) for k in items}
    items.sort(key=lambda k: first[k['char']])
    lessons = []
    for n in range(count):
        batch = items[len(items) * n // count:len(items) * (n + 1) // count]
        lesson = bc.kanji_lesson(n + 1, batch, items)
        for k in batch:
            k['lesson'] = lesson['id']
        lessons.append(lesson)
    print('kanji không có từ ví dụ:', ''.join(lonely) or 'không')
    return lessons, items


def lesson_ids(day):
    return [t['id'] for t in day['tasks'] if t['type'] == 'lesson']


def review(days, lessons, title=None, words=None):
    task = {'type': 'review', 'lessons': lessons, 'kana': [], 'days': days}
    if title:
        task.update(title=title, words=words)
    return task


def build_plan(base, lessons, vocab, kanji):
    """Mỗi ngày học: 1 bài từ vựng, 1 bài kanji, các bài ngữ pháp/đọc/nghe/công sở theo thứ tự cũ; ôn sau mỗi 6 ngày."""
    core = [i for d in base if d['phase'] == 'core' for i in lesson_ids(d) if not REPLACED.match(i)]
    total = len(vocab)
    slots = [[] for _ in range(total)]
    for i, lid in enumerate(core):
        slots[i * total // len(core)].append(lid)
    plan, block, stage = [], [], 1

    def add(phase, title, tasks):
        plan.append({'day': len(plan) + 1, 'phase': phase, 'title': title, 'minutes': 0, 'tasks': tasks})

    def close_block():
        days = [d['day'] for d in block]
        add('core', f'Ôn tập ngày {days[0]}–{days[-1]}', [review(days, [i for d in block for i in lesson_ids(d)])])
        block.clear()

    for n, ((lesson, theme), k) in enumerate(zip(vocab, kanji)):
        for lid in slots[n]:
            hub = re.fullmatch(r'ngu-phap-n3__nhom-(\d+)', lid)
            stage = int(hub[1]) if hub else stage
        ids = [lesson['id'], k['id'], *slots[n]]
        add('core', f'Chặng {stage}: {STAGES[stage - 1]} · {theme}', [{'type': 'lesson', 'id': i} for i in ids])
        block.append(plan[-1])
        if len(block) == 6:
            close_block()
    if block:
        close_block()

    for label, ids, parts, size in (('kanji', [k['id'] for k in kanji], 5, 30),
                                    ('từ vựng', [v['id'] for v, _ in vocab], 8, 60)):
        for p in range(parts):
            part = ids[len(ids) * p // parts:len(ids) * (p + 1) // parts]
            add('exam', f'Ôn {label} ({p + 1}/{parts}): {len(part)} bài',
                [review([len(plan) + 1], part, f'Kiểm tra {label} phần {p + 1}/{parts}', size)])

    # các ngày đề thi giữ nguyên, chỉ đánh số lại; bỏ các ngày tự ôn toàn bộ của lộ trình cũ
    renumber = {}
    for d in base:
        if d['phase'] != 'exam' or any(t['type'] == 'review' and t['days'] == [d['day']] for t in d['tasks']):
            continue
        tasks, title = [], d['title']
        for t in d['tasks']:
            if t['type'] == 'review':
                days = [renumber[x] for x in t['days']]
                tasks.append(review(days, [i for x in days for i in lesson_ids(plan[x - 1])]))
                title = f'Ôn tập ngày {days[0]}–{days[-1]}'
            else:
                tasks.append(dict(t))
        add('exam', title, tasks)
        renumber[d['day']] = len(plan)

    for day in plan:
        day['minutes'] = sum(
            (45 if t['days'] == [day['day']] else 30) if t['type'] == 'review' else
            140 if 'day-du' in t['id'] else
            MINUTES[lessons[t['id']]['category']]
            + (5 if lessons[t['id']]['category'] == 'grammar' and any(b['t'] == 'listen' for b in lessons[t['id']]['blocks']) else 0)
            for t in day['tasks'])
    used = [i for d in plan for i in lesson_ids(d)]
    assert len(used) == len(set(used)), 'bài lặp trong lộ trình'
    assert all(i in lessons for i in used), [i for i in used if i not in lessons]
    return plan


def main():
    for current, saved in (('plan.json', 'plan.goc.json'), ('kanji.json', 'kanji.goc.json')):
        if not os.path.exists(SRC + saved):  # bản gốc trước lần build đầu tiên
            shutil.copy(OUT + current, SRC + saved)
    table, new = hanviet_table()
    themes = vocabulary(table)
    patterns = {g['id']: g['pattern'] for g in load(JLPT + 'grammar/n3.json')}
    grammar = bc.rows('grammar.tsv')
    assert {r[0] for r in grammar} == set(patterns), 'ngữ pháp chưa đủ'

    index = load(OUT + 'index.json')
    lessons = {m['id']: load(f'{OUT}lessons/{m["id"]}.json') for m in index if not REPLACED.match(m['id'])}

    for n in range(1, len(STAGES) + 1):
        lesson = lessons[f'ngu-phap-n3__nhom-{n:02}']
        blocks = [b for b in lesson['blocks'] if not (b['t'] == 'html' and b['html'].startswith(MARK))]
        extra = bc.grammar_block(n, grammar, patterns)
        lesson['blocks'] = blocks + ([extra] if extra else [])

    vocab = vocab_lessons(themes)
    all_words = []
    for lesson, _ in vocab:
        lessons[lesson['id']] = lesson
        all_words += [dict(w, lesson=lesson['id']) for w in lesson['blocks'][0]['items']]
    kanji, all_kanji = kanji_lessons(len(vocab), all_words, new)
    lessons.update({k['id']: k for k in kanji})

    dead = re.compile(r'<a [^>]*href=\\?"/courses/n3/library/(?:tu-vung-n3__|kanji-n3__(?!theo))[^"\\]*\\?"[^>]*>(.*?)</a>')
    old = '<section data-gen="lo-trinh-cu"><p><b>Lưu ý:</b> bài này viết theo cấu trúc khoá cũ, số chữ, số từ và tên chủ đề không còn khớp. Hãy học theo lộ trình ngày của khoá.</p></section>'
    for lesson in lessons.values():
        for b in lesson['blocks']:
            if b['t'] == 'html':
                b['html'] = dead.sub(r'\1', b['html'])
        if lesson['id'] in OUTDATED and lesson['blocks'][0].get('html') != old:
            lesson['blocks'].insert(0, {'t': 'html', 'html': old})

    plan = build_plan(load(SRC + 'plan.goc.json'), lessons, vocab, kanji)
    for name in os.listdir(OUT + 'lessons'):
        if name[:-5] not in lessons:
            os.remove(OUT + 'lessons/' + name)
    for lesson in lessons.values():
        write(f'{OUT}lessons/{lesson["id"]}.json', lesson)
    write(OUT + 'index.json', [{'id': l['id'], 'title': l['title'], 'category': l['category'],
                                'quizzes': sum(b['t'] == 'quiz' for b in l['blocks']),
                                'listens': sum(b['t'] == 'listen' for b in l['blocks'])} for l in lessons.values()])
    write(OUT + 'vocab.json', all_words)
    write(OUT + 'kanji.json', all_kanji)
    write(OUT + 'grammar.json', [{'id': i, 'meaning': meaning, 'formation': form, 'example': ruby(ja), 'exampleVi': vi}
                                 for i, _, meaning, form, ja, vi in grammar])
    write(OUT + 'plan.json', plan)
    write(f'{ROOT}/public/n3/cards.json', bc.cards(lessons.values(), all_words, all_kanji))
    print('bài', len(lessons), 'từ', len(all_words), 'kanji', len(all_kanji), 'ngữ pháp', len(grammar),
          'ngày', len(plan), 'phút core tối đa', max(d['minutes'] for d in plan if d['phase'] == 'core'))


if __name__ == '__main__':
    main()
