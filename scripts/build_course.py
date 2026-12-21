#!/usr/bin/env python3
"""Dựng phần từ vựng, kanji, ngữ pháp và lộ trình một cấp từ OpenJLPT + phần tiếng Việt trong scripts/<cấp>/.

Chạy: python3 scripts/build_course.py n5   (hoặc n4; chạy lại nhiều lần được).
Bài đọc, nghe, công sở, đề thi và bài Minna giữ nguyên, chỉ bài Minna được thêm bảng mẫu câu."""
import hashlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HAN = re.compile('[一-龯々]')
MARK = '<section data-gen="ngu-phap">'
UNITS = 25
# bài Minna đầu tiên của cấp và tên tệp bài Minna
LEVELS = {'n5': (1, 'minna-'), 'n4': (26, 'ngu-phap-minna-no-nihongo-bai-')}
# bài hướng dẫn (chỉ có trong thư viện) còn mô tả cấu trúc khoá cũ
OUTDATED = {'n4': ('jlpt-n4__thu-thach-60-ngay', 'lo-trinh-on-n4-6-thang-thi-thang-7-2027')}


def use(level):
    global LEVEL, FIRST, MINNA, SRC, OUT
    LEVEL = level
    FIRST, MINNA = LEVELS[level]
    SRC, OUT = f'{ROOT}/scripts/{level}/', f'{ROOT}/src/data/{level}/'


use('n5')


def load(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def write(path, data):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, separators=(',', ':'))


def rows(name):
    with open(SRC + name, encoding='utf-8') as f:
        return [line.split('|') for line in f.read().split('\n') if line]


def ruby(spec):
    return re.sub(r'([一-龯々]+)\[([^\]]+)\]', r'<ruby>\1<rt>\2</rt></ruby>', spec)


def word_ruby(word, reading):
    """食べる + たべる -> <ruby>食<rt>た</rt></ruby>べる; phần kana trùng nhau để ngoài ruby."""
    if not HAN.search(word) or word == reading:
        return word
    pieces = re.split('([一-龯々]+)', word)
    pattern = ''.join('(.+?)' if HAN.search(p) else re.escape(p) for p in pieces if p)
    m = re.fullmatch(pattern, reading)
    if not m:
        return f'<ruby>{word}<rt>{reading}</rt></ruby>'
    reads = iter(m.groups())
    return ''.join(f'<ruby>{p}<rt>{next(reads)}</rt></ruby>' if HAN.search(p) else p for p in pieces if p)


def order(seed, items):
    """Trộn cố định theo nội dung để build lại không đổi."""
    return sorted(items, key=lambda x: hashlib.md5((seed + x).encode()).hexdigest())


def quiz(lid, q, correct, wrong, explain):
    options = order(lid + q, [correct, *wrong])
    return {'t': 'quiz', 'id': hashlib.md5((lid + q + correct).encode()).hexdigest()[:12], 'q': q,
            'options': [{'html': o, 'correct': o == correct} for o in options], 'explain': explain}


def vocabulary():
    source = load(ROOT + '/src/data/openjlpt/json/vocab/' + LEVEL + '.json')
    mine = {r[0]: r[1:] for r in rows('words.tsv')}
    unit_of = {}
    with open(SRC + 'units.txt', encoding='utf-8') as f:
        for n, line in enumerate((x for x in f.read().split('\n') if x.strip()), 1):
            for name in line.split():
                unit_of.setdefault(name, n)
    out = {n: [] for n in range(1, UNITS + 1)}
    for v in source:
        word, reading = v['word'], v['reading']
        assert word in mine, ('thiếu tiếng Việt trong words.tsv', word)
        hanviet, meaning, example, vi = mine[word]
        example = ruby(example)
        assert not HAN.search(word) or hanviet, ('thiếu Hán Việt', word)
        out[unit_of[word]].append({'jp': word_ruby(word, reading), 'word': word, 'reading': reading, 'hanviet': hanviet.upper(),
                                   'tags': [], 'meaning': meaning, 'example': example, 'exampleVi': vi, 'note': ''})
    return out


def kanji_by_unit(words):
    mine = {k['char']: k for k in load(SRC + 'kanji.json')}
    source = load(ROOT + '/src/data/openjlpt/json/kanji/' + LEVEL + '.json')
    first = {k['character']: next((n for n in words if any(k['character'] in w['word'] for w in words[n])), UNITS) for k in source}
    queue = sorted(source, key=lambda k: first[k['character']])
    size, rest = divmod(len(queue), UNITS)
    out = {}
    for n in range(1, UNITS + 1):
        cut = size + (n <= rest)
        batch, queue = queue[:cut], queue[cut:]
        items = []
        for k in batch:
            items.append(dict(mine[k['character']]))
        out[n] = items
    assert not queue
    return out


def grammar_block(n, table, patterns):
    body = ''.join(
        f'<h3 lang="ja">{patterns[i]}</h3><p><b>{meaning}</b> · Cấu trúc: <span lang="ja">{ruby(form)}</span></p>'
        f'<div lang="ja">{ruby(ja)}</div><p>{vi}</p>' for i, unit, meaning, form, ja, vi in table if int(unit) == n)
    return {'t': 'html', 'html': f'{MARK}<h2>Mẫu câu {LEVEL.upper()} của bài này</h2>{body}</section>'} if body else None


def vocab_lesson(n, part, items):
    lid = f'tu-{LEVEL}__bai-{n}{part}'
    quizzes = []
    for w in order(lid, [x['word'] for x in items])[:5]:
        item = next(x for x in items if x['word'] == w)
        wrong = order(lid + w, sorted({x['meaning'] for x in items} - {item['meaning']}))[:3]
        quizzes.append(quiz(lid, f'<span lang="ja">{item["jp"]}</span> nghĩa là gì?', item['meaning'], wrong,
                            f'{item["jp"]}: {item["meaning"]}'))
    title = f'Từ vựng {LEVEL.upper()} · bài {n} (phần {1 if part == "a" else 2}, {len(items)} từ)'
    return {'id': lid, 'title': title, 'category': 'vocab', 'blocks': [{'t': 'words', 'items': items}, *quizzes]}


def kanji_lesson(n, items, pool):
    lid = f'kanji-{LEVEL}__theo-bai-{n}'
    quizzes = []
    for k in items:
        wrong = order(lid + k['char'], sorted({x['hanviet'] for x in pool} - {k['hanviet']}))[:3]
        quizzes.append(quiz(lid, f'Âm Hán Việt của <span lang="ja">{k["char"]}</span> là gì?', k['hanviet'], wrong,
                            f'{k["char"]}: {k["hanviet"]} · {k["meaning"]}'))
    chars = ' '.join(k['char'] for k in items)
    return {'id': lid, 'title': f'Kanji {LEVEL.upper()} · bài {n}: {chars}', 'category': 'kanji',
            'blocks': [{'t': 'kanji', 'items': items}, *quizzes]}


def cards(lessons, words, kanji):
    merged = {}
    for w in words:
        key = w['word'] + '|' + w['reading']
        merged[key] = {**{k: w[k] for k in ('jp', 'word', 'reading', 'hanviet', 'meaning', 'example', 'exampleVi')},
                       'key': key, 'lessons': [w['lesson']]}
    quizzes = []
    for l in lessons:
        exam = any(b['t'] == 'section' for b in l['blocks'])
        for i, b in enumerate(l['blocks']):
            if b['t'] == 'quiz' and not b.get('context'):
                prev = l['blocks'][i - 1] if i else None
                listen = prev if prev and prev['t'] == 'listen' else None
                if not (exam and listen):
                    quizzes.append({'lesson': l['id'], 'quiz': b, 'listen': listen})
    return {'words': list(merged.values()), 'kanji': kanji, 'quizzes': quizzes}


def rebuild_plan(plan, lessons):
    """Giữ khung ngày cũ; thay các bài từ vựng, kanji bằng bài mới theo số bài Minna."""
    replaced = re.compile(rf'(tu-vung-{LEVEL}__|tu-{LEVEL}__|kanji-{LEVEL}__)')
    second = None
    for day in plan:
        ids = [t['id'] for t in day['tasks'] if t['type'] == 'lesson']
        minna = next((int(i[len(MINNA):]) for i in ids if i.startswith(MINNA)), None)
        day['tasks'] = [t for t in day['tasks'] if not (t['type'] == 'lesson' and replaced.match(t['id']))]
        review = any(t['type'] == 'review' for t in day['tasks'])
        new = [f'tu-{LEVEL}__bai-{minna}a'] if minna else []
        if second and not minna and not review:
            new = [f'tu-{LEVEL}__bai-{second}b', f'kanji-{LEVEL}__theo-bai-{second}']
            second = None
        if minna:
            assert not second, ('bài chưa có ngày học nửa sau', second)
            second = minna
        at = 1 if minna else 0
        day['tasks'][at:at] = [{'type': 'lesson', 'id': i} for i in new]
    assert not second
    # ngày ôn gom toàn bộ kanji / từ vựng (tự trỏ tới chính nó) được chia lại theo bài mới
    for prefix, label in ((f'kanji-{LEVEL}__', 'Ôn kanji'), (f'tu-{LEVEL}__', 'Ôn từ vựng')):
        targets = [d for d in plan if d['title'].startswith(label + ' (')]
        ids = sorted((i for i in lessons if i.startswith(prefix)),
                     key=lambda i: (int(re.search(r'bai-(\d+)', i)[1]), i))
        for k, day in enumerate(targets):
            part = ids[len(ids) * k // len(targets):len(ids) * (k + 1) // len(targets)]
            day['title'] = f'{label} ({k + 1}/{len(targets)}): {len(part)} bài'
            for t in day['tasks']:
                if t['type'] == 'review':
                    t['lessons'] = part
    by_day = {d['day']: d for d in plan}
    minutes = {'vocab': 20, 'grammar': 20, 'kanji': 20, 'reading': 10, 'listening': 20, 'mock': 25, 'guide': 10, 'work': 20}
    for day in plan:
        for t in day['tasks']:
            if t['type'] == 'review' and t['days'] != [day['day']]:
                t['lessons'] = [x['id'] for d in t['days'] for x in by_day[d]['tasks'] if x['type'] == 'lesson']
        day['title'] = day['title'].replace(', tra 150 kanji', '')
        day['minutes'] = sum(
            (45 if t.get('days') == [day['day']] else 30) if t['type'] != 'lesson' else 90 if 'day-du' in t['id'] else
            minutes[lessons[t['id']]['category']] + (5 if lessons[t['id']]['category'] == 'grammar'
                                                     and any(b['t'] == 'listen' for b in lessons[t['id']]['blocks']) else 0)
            for t in day['tasks'])
    used = [t['id'] for d in plan for t in d['tasks'] if t['type'] == 'lesson']
    assert len(used) == len(set(used)), 'bài lặp trong lộ trình'
    assert all(i in lessons for i in used), [i for i in used if i not in lessons]
    return plan


def main():
    use(sys.argv[1])
    words = vocabulary()
    kanji = kanji_by_unit(words)
    patterns = {g['id']: g['pattern'] for g in load(ROOT + '/src/data/openjlpt/json/grammar/' + LEVEL + '.json')}
    table = rows('grammar.tsv')
    assert {r[0] for r in table} == set(patterns), 'ngữ pháp chưa đủ'

    index = load(OUT + 'index.json')
    generated = re.compile(rf'(tu-vung-{LEVEL}__|tu-{LEVEL}__|kanji-{LEVEL}__)')
    lessons = {m['id']: load(f'{OUT}lessons/{m["id"]}.json') for m in index if not generated.match(m['id'])}

    for n in range(1, UNITS + 1):
        minna = FIRST + n - 1
        lesson, blocks, skip = lessons[f'{MINNA}{minna}'], [], False
        for b in lesson['blocks']:  # bỏ danh sách "Từ bổ sung" cũ và bảng mẫu câu của lần build trước
            if b['t'] == 'html' and b['html'].startswith('<h2>Từ bổ sung</h2>'):
                skip = True
            elif skip and b['t'] == 'words':
                skip = False
            elif not (b['t'] == 'html' and b['html'].startswith(MARK)):
                blocks.append(b)
        extra = grammar_block(minna, table, patterns)
        lesson['blocks'] = blocks + ([extra] if extra else [])

    pool = [k for items in kanji.values() for k in items]
    all_words, all_kanji = [], []
    for n in range(1, UNITS + 1):
        minna, half = FIRST + n - 1, (len(words[n]) + 1) // 2
        for part, items in (('a', words[n][:half]), ('b', words[n][half:])):
            lesson = vocab_lesson(minna, part, items)
            lessons[lesson['id']] = lesson
            all_words += [dict(w, lesson=lesson['id']) for w in items]
        lesson = kanji_lesson(minna, kanji[n], pool)
        for k in kanji[n]:
            k['lesson'] = lesson['id']
        lessons[lesson['id']] = lesson
        all_kanji += kanji[n]

    # liên kết trong bài cũ trỏ tới bài đã thay thì chỉ giữ lại chữ
    dead = re.compile(rf'<a [^>]*href=\\?"/courses/{LEVEL}/library/(?:tu-vung-{LEVEL}__|kanji-{LEVEL}__(?!theo))[^"\\]*\\?"[^>]*>(.*?)</a>')
    for lid, lesson in lessons.items():
        for b in lesson['blocks']:
            if b['t'] == 'html':
                b['html'] = dead.sub(r'\1', b['html'])

    # lời giải đề và bài hướng dẫn còn nhắc tên bài cũ
    old = '<section data-gen="lo-trinh-cu"><p><b>Lưu ý:</b> bài này viết theo cấu trúc khoá cũ, số chữ, số từ và tên chủ đề không còn khớp. Hãy học theo lộ trình ngày của khoá.</p></section>'
    for lesson in lessons.values():
        for b in lesson['blocks']:
            for key in ('html', 'explain'):
                if LEVEL == 'n4' and key in b:
                    b[key] = (b[key].replace('150 Kanji N4', 'các bài Kanji N4')
                              .replace('Từ vựng N4 chủ đề ', 'từ vựng N4 về '))
        if lesson['id'] in OUTDATED.get(LEVEL, ()) and lesson['blocks'][0].get('html') != old:
            lesson['blocks'].insert(0, {'t': 'html', 'html': old})

    plan = rebuild_plan(load(OUT + 'plan.json'), lessons)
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
                                 for i, _, meaning, form, ja, vi in table])
    write(OUT + 'plan.json', plan)
    write(f'{ROOT}/public/{LEVEL}/cards.json', cards(lessons.values(), all_words, all_kanji))
    print('bài', len(lessons), 'từ', len(all_words), 'kanji', len(all_kanji), 'ngữ pháp', len(table),
          'ngày', len(plan), 'phút tối đa', max(d['minutes'] for d in plan))


if __name__ == '__main__':
    main()
