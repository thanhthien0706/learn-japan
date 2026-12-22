#!/usr/bin/env python3
"""Dựng khoá N2 từ OpenJLPT + nội dung tiếng Việt và bài soạn trong scripts/n2/.

Chạy: python3 scripts/build_n2.py (chạy lại nhiều lần được; audio đã có thì dùng lại).
Khác N3: bài đọc, nghe, công sở, đề thi và hướng dẫn được dựng từ tệp văn bản (reading/listening/work/mock/guides.txt),
audio là giọng máy (macOS `say` + ffmpeg)."""
import hashlib
import math
import os
import re
import subprocess
import tempfile

import build_course as bc
import build_n3 as b3
from build_course import ROOT, load, write, ruby, word_ruby, order, quiz

bc.LEVELS['n2'] = (1, '')
bc.use('n2')
SRC, OUT = bc.SRC, bc.OUT
JLPT = ROOT + '/src/data/openjlpt/json/'
AUDIO = ROOT + '/public/n2/audio/'
PER_LESSON = 25
EXTRA_CAP = 35  # số phút tối đa của các bài ngoài từ vựng + kanji trong một ngày học
NOTE = 'Nội dung do trợ lý soạn bổ sung (không lấy từ sách hay đề chính thức), hãy đối chiếu sách nếu thấy nghi ngờ.'
VOICE = {'F': 'Kyoko', 'M': 'Reed', 'N': 'Eddy'}
LABEL = {'F': '女', 'M': '男'}
VI_LABEL = {'F': 'Nữ', 'M': 'Nam', 'N': 'Đề'}
STAGES = ['Thời điểm, bối cảnh trang trọng', 'Theo, ứng với', 'Phạm vi và chủ đề', 'Giới hạn và ngoại lệ', 'Thêm vào',
          'Bất kể, không ảnh hưởng', 'Đối lập', 'Lý do', 'Lý do tiêu cực, mức độ cảm xúc', 'Trình tự thời gian',
          'Phán đoán theo góc nhìn', 'Khả năng và không thể', 'Không thể không, chỉ là', 'Phủ định bộ phận, điều kiện',
          'Trạng thái, cảm xúc, cách diễn đạt']
# Hán Việt theo từ khi chữ đọc khác âm mặc định
b3.HANVIET.update({
    '重役': 'TRỌNG DỊCH', '重量': 'TRỌNG LƯỢNG', '長所': 'TRƯỜNG SỞ', '長女': 'TRƯỞNG NỮ', '長男': 'TRƯỞNG NAM',
    '会長': 'HỘI TRƯỞNG', '局長': 'CỤC TRƯỞNG', '店長': 'ĐIẾM TRƯỞNG', '成長': 'THÀNH TRƯỞNG', '船長': 'THUYỀN TRƯỞNG',
    '身長': 'THÂN TRƯỜNG', '延長': 'DIÊN TRƯỜNG', '長期': 'TRƯỜNG KỲ',
})
# từ ví dụ cho các chữ không xuất hiện trong danh sách từ N5-N2
EXTRA_WORDS = {
    '諸': ('諸国', 'しょこく', 'các nước'), '翌': ('翌日', 'よくじつ', 'ngày hôm sau'), '兆': ('一兆', 'いっちょう', 'một nghìn tỷ'),
    '殿': ('宮殿', 'きゅうでん', 'cung điện'), '冊': ('一冊', 'いっさつ', 'một quyển'), '匹': ('一匹', 'いっぴき', 'một con'),
    '隻': ('一隻', 'いっせき', 'một chiếc (tàu)'), '伺': ('伺う', 'うかがう', 'đến thăm, hỏi (khiêm nhường)'),
}
MINUTES = dict(b3.MINUTES, reading=15, listening=20, work=20, mock=25, guide=10)


# ---------- âm thanh ----------
def tts_text(spec):
    """Chữ Hán -> cách đọc trong [], bỏ khoảng trắng, thẻ HTML và lời chỉ dẫn trong ngoặc ở đầu câu."""
    s = re.sub(r'^（[^）]*）', '', spec)
    s = re.sub(r'[一-龯々]+\[([^\]]+)\]', r'\1', s)
    s = re.sub(r'<[^>]+>', '', s).replace('★', 'ほし')
    return re.sub(r'\s+', '', s)


def make_audio(prefix, parts):
    """parts: [(giọng, văn bản, giây lặng sau câu)] -> đường dẫn công khai của m4a (dùng lại nếu đã có)."""
    name = f'{prefix}-{hashlib.md5(repr(parts).encode()).hexdigest()[:12]}.m4a'
    path = AUDIO + name
    if not os.path.exists(path):
        with tempfile.TemporaryDirectory() as tmp:
            cmd, graph = ['ffmpeg', '-y', '-loglevel', 'error'], ''
            for i, (voice, text, pause) in enumerate(parts):
                wav = f'{tmp}/{i}.aiff'
                subprocess.run(['say', '-v', voice, '-r', '165', '-o', wav, text], check=True)
                cmd += ['-i', wav, '-f', 'lavfi', '-t', str(pause), '-i', 'anullsrc=r=22050:cl=mono']
                graph += (f'[{2 * i}:a]aresample=22050,aformat=channel_layouts=mono[s{2 * i}];'
                          f'[{2 * i + 1}:a]aformat=sample_rates=22050:channel_layouts=mono[s{2 * i + 1}];')
            n = 2 * len(parts)
            graph += ''.join(f'[s{i}]' for i in range(n)) + f'concat=n={n}:v=0:a=1[out]'
            cmd += ['-filter_complex', graph, '-map', '[out]', '-c:a', 'aac', '-b:a', '40k', path]
            subprocess.run(cmd, check=True)
    return f'/n2/audio/{name}'


# ---------- đọc tệp nội dung ----------
def parse(name):
    """-> [{'id','title','intro','items'}]; item: {'t': O/S/T/V/N/P/R, 'text'} hoặc
    {'t': 'L', title, situation, lines[(giọng, ja, vi)], 'quiz': Q|None} hoặc {'t': 'Q', q, right[], wrong[], explain, listen}."""
    lessons, cur, listen, quiz_ = [], None, None, None
    with open(SRC + name, encoding='utf-8') as f:
        text = f.read()
    for line in (l for l in text.split('\n') if l.strip()):
        if line.startswith('@ '):
            lid, title, intro = line[2:].split('|', 2)
            cur = {'id': lid, 'title': title, 'intro': intro, 'items': []}
            lessons.append(cur)
            listen = quiz_ = None
            continue
        if line[0] in '+-' and line[1:2] == ' ':
            quiz_['right' if line[0] == '+' else 'wrong'].append(line[2:])
            continue
        key, _, rest = line.partition(': ')
        if key == 'Q':
            quiz_ = {'t': 'Q', 'q': rest, 'right': [], 'wrong': [], 'explain': '', 'listen': listen}
            if listen:
                listen['quiz'] = quiz_
            cur['items'].append(quiz_)
            listen = None
        elif key == 'E':
            quiz_['explain'] = rest
        elif key == 'L':
            title, _, situation = rest.partition('|')
            listen = {'t': 'L', 'title': title, 'situation': situation, 'lines': [], 'quiz': None}
            cur['items'].append(listen)
            quiz_ = None
        elif key in ('N', 'F', 'M') and listen is not None:
            ja, _, vi = rest.partition('|')
            listen['lines'].append((key, ja, vi))
        elif key in ('O', 'T', 'V', 'N', 'S', 'P', 'R'):
            cur['items'].append({'t': key, 'text': rest})
            listen = quiz_ = None
        else:
            raise ValueError(('dòng không hiểu', name, line[:60]))
    return lessons


def html_block(html):
    return {'t': 'html', 'html': html}


def listen_block(prefix, item, options=None):
    """Khối nghe từ một mục L; options: các lựa chọn đã xáo (câu đáp nhanh) đọc nối sau câu hỏi."""
    parts, lines, vi = [], [], []
    for who, ja, v in item['lines']:
        if who == 'N':
            lines.append(f'<em>{ruby(ja)}</em>')
            parts.append((VOICE['N'], tts_text(ja), 0.9))
        else:
            lines.append(f'<strong>{LABEL[who]}：</strong>{ruby(ja)}')
            parts.append((VOICE[who], tts_text(ja), 0.7 if not options else 1.2))
        if v:
            vi.append(f'{VI_LABEL[who]}: {v}')
    if options:
        answerer = 'M' if item['lines'][0][0] == 'F' else 'F'
        for n, spec in enumerate(options, 1):
            lines.append(f'<strong>{LABEL[answerer]}：</strong>{"１２３"[n - 1]}．{ruby(spec)}')
            parts.append((VOICE[answerer], f'{n}番。' + tts_text(spec), 0.8))
    situation = ('Nghe một câu rồi chọn câu đáp phù hợp nhất.' if item['situation'] == 'spoken'
                 else ruby(item['situation']))
    return {'t': 'listen', 'title': item['title'], 'audio': make_audio(prefix, parts), 'image': None,
            'situation': situation, 'lines': lines, 'vi': vi}


def render(lesson, category, prefix, exam=False):
    """Các mục của một bài trong tệp văn bản -> bài hoàn chỉnh (blocks)."""
    lid, items = lesson['id'], lesson['items']
    audio = ' Âm thanh là giọng máy, có thể kém tự nhiên hơn người thật.' if prefix in ('nghe', 'work', 'mock') else ''
    blocks = [html_block(f'<p>{NOTE}{audio}</p><p>{lesson["intro"]}</p>')]
    passage, table, in_passage = [], [], False
    roles = sum(1 for it in items if it['t'] == 'R')
    done_roles = 0

    def flush():
        nonlocal passage, table
        if passage:
            blocks.append(html_block('<div lang="ja">' + ''.join(f'<p>{ruby(t)}</p>' for t in passage) + '</div>'))
            passage = []
        if table:
            rows = ''.join(f'<tr><td lang="ja">{ruby(ja)}</td><td>{vi}</td></tr>' for ja, vi in table)
            blocks.append(html_block(f'<h3>Mẫu câu cần nhớ</h3><table><tbody>{rows}</tbody></table>'))
            table = []

    for it in items:
        t = it['t']
        if t == 'T':
            passage.append(it['text'])
            in_passage = True
            continue
        if t == 'P':
            ja, _, vi = it['text'].partition('|')
            table.append((ja, vi))
            continue
        flush()
        if t == 'V':
            blocks.append(html_block(f'<details><summary>Xem bản dịch tiếng Việt</summary><p>{it["text"]}</p></details>'))
        elif t == 'N':
            blocks.append(html_block(f'<p>{it["text"]}</p>'))
        elif t == 'O':
            blocks.append(html_block(f'<h3>{ruby(it["text"])}</h3>'))
            in_passage = False
        elif t == 'S':
            title, minutes, score = it['text'].split('|')
            blocks.append({'t': 'section', 'title': title, 'minutes': int(minutes), 'score': score})
            in_passage = False
        elif t == 'R':
            task, ja1, vi1, ja2, vi2 = it['text'].split('|')
            done_roles += 1
            parts = [(VOICE['F'], tts_text(ja1), 6.0), (VOICE['M'], tts_text(ja2), 0.5)]
            blocks.append({'t': 'listen', 'title': f'Luyện nói {done_roles}/{roles}', 'audio': make_audio(prefix, parts),
                           'image': None, 'situation': task,
                           'lines': [f'<strong>相手：</strong>{ruby(ja1)}', f'<strong>私：</strong>{ruby(ja2)}'],
                           'vi': [vi1, f'Bạn: {vi2}']})
        elif t == 'L':
            if it['quiz'] is None:
                blocks.append(listen_block(prefix, it))
        elif t == 'Q':
            lis = it['listen']
            spoken = lis is not None and lis['situation'] == 'spoken'
            q = ruby(lis['lines'][0][1]) if exam and spoken else ruby(it['q'])
            blk = quiz(lid, f'<span lang="ja">{q}</span>', f'<span lang="ja">{ruby(it["right"][0])}</span>',
                       [f'<span lang="ja">{ruby(w)}</span>' for w in it['wrong']], ruby(it['explain']))
            if lis is not None:
                specs = [re.sub(r'</?span[^>]*>', '', o['html']) for o in blk['options']] if spoken else None
                blocks.append(listen_block(prefix, lis, [re.sub(r'<ruby>(.*?)<rt>(.*?)</rt></ruby>', r'\1[\2]', s) for s in specs]
                                           if specs else None))
            elif in_passage and category in ('reading', 'mock'):
                blk['context'] = True
            blocks.append(blk)
    flush()
    return {'id': lid, 'title': lesson['title'], 'category': category, 'blocks': blocks}


def content_lessons():
    out = {}
    for name, category, prefix, exam in (('reading.txt', 'reading', 'doc', False), ('listening.txt', 'listening', 'nghe', False),
                                         ('work.txt', 'work', 'work', False), ('mock.txt', 'mock', 'mock', True),
                                         ('guides.txt', 'guide', 'doc', False)):
        for lesson in parse(name):
            out[lesson['id']] = render(lesson, category, prefix, exam)
    return out


# ---------- từ vựng, kanji ----------
def hanviet_table():
    table = {}
    for path in (ROOT + '/scripts/n3/hanviet.txt', SRC + 'hanviet.txt'):
        with open(path, encoding='utf-8') as f:
            table.update({t[0]: t[1:] for t in f.read().split()})
    for path in (ROOT + '/scripts/n3/kanji.tsv', SRC + 'kanji.tsv'):
        with open(path, encoding='utf-8') as f:
            table.update({e.split(' ', 2)[0]: e.split(' ', 2)[1] for e in f.read().strip().split(';') if e})
    for path in (ROOT + '/scripts/n5/kanji.json', ROOT + '/scripts/n4/kanji.json', ROOT + '/src/data/n3/kanji.json'):
        table.update({k['char']: k['hanviet'] for k in load(path)})
    return {c: re.split(r'[,/(]', v)[0].strip().upper() for c, v in table.items()}


def vocabulary(table):
    source = load(JLPT + 'vocab/n2.json')
    mine = {r[0]: r[1:] for r in bc.rows('words.tsv')}
    themes, missing = {t: [] for t in b3.THEMES}, set()
    for v in source:
        word, reading = v['word'], v['reading']
        assert word in mine, ('thiếu tiếng Việt trong words.tsv', word)
        theme, meaning, example, vi = mine[word]
        themes[theme].append({'jp': word_ruby(word, reading), 'word': word, 'reading': reading,
                              'hanviet': b3.hanviet_of(word, table, missing), 'tags': [], 'meaning': meaning,
                              'example': ruby(example), 'exampleVi': vi, 'note': ''})
    assert not missing, ('thiếu Hán Việt', ''.join(sorted(missing)))
    return themes


def vocab_lessons(themes):
    parts = {}
    for t, items in themes.items():
        n = max(1, math.ceil(len(items) / PER_LESSON))
        parts[t] = [items[len(items) * i // n:len(items) * (i + 1) // n] for i in range(n)]
    queue = [(t, i) for i in range(max(map(len, parts.values()))) for t in b3.THEMES if i < len(parts[t])]
    out = []
    for number, (t, i) in enumerate(queue, 1):
        lid, items = f'tu-n2__bai-{number}', parts[t][i]
        quizzes = []
        for w in order(lid, [x['word'] for x in items])[:5]:
            item = next(x for x in items if x['word'] == w)
            wrong = order(lid + w, sorted({x['meaning'] for x in items} - {item['meaning']}))[:3]
            quizzes.append(quiz(lid, f'<span lang="ja">{item["jp"]}</span> nghĩa là gì?', item['meaning'], wrong,
                                f'{item["jp"]}: {item["meaning"]}'))
        title = f'Từ vựng N2 · bài {number}: {b3.THEMES[t]} ({len(items)} từ)'
        out.append(({'id': lid, 'title': title, 'category': 'vocab',
                     'blocks': [{'t': 'words', 'items': items}, *quizzes]}, b3.THEMES[t]))
    return out


def kanji_lessons(count, words):
    source = load(JLPT + 'kanji/n2.json')
    with open(SRC + 'kanji.tsv', encoding='utf-8') as f:
        mine = {e.split(' ', 2)[0]: e.split(' ', 2)[1:] for e in f.read().strip().split(';') if e}
    lower = [w for level in ('n3', 'n4', 'n5') for w in load(f'{ROOT}/src/data/{level}/vocab.json')]
    items, lonely = [], []
    for k in source:
        c = k['character']
        hanviet, meaning = mine[c]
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


# ---------- ngữ pháp ----------
def furigana(spec):
    """{漢|かん} của OpenJLPT -> thẻ ruby."""
    return re.sub(r'\{([^|}]+)\|([^}]+)\}', r'<ruby>\1<rt>\2</rt></ruby>', spec)


def grammar_lessons(rows, source):
    by_id = {g['id']: g for g in source}
    lessons = []
    for n in range(1, len(STAGES) + 1):
        lid = f'ngu-phap-n2__chang-{n:02}'
        stage = [r for r in rows if int(r[1]) == n]
        body, pool, parts = '', [r[2] for r in stage], []
        for i, (gid, _, meaning, form, ja, vi) in enumerate(stage):
            g = by_id[gid]
            extra = ''.join(f'<div lang="ja">{furigana(e.get("furigana") or e["ja"])}</div><p>{e["en"]}</p>'
                            for e in g.get('examples', [])[:2])
            body += (f'<h3 lang="ja">{g["pattern"]}</h3><p><b>{meaning}</b> · Cấu trúc: <span lang="ja">{ruby(form)}</span></p>'
                     f'<div lang="ja">{ruby(ja)}</div><p>{vi}</p>'
                     + (f'<details><summary>Thêm ví dụ (kèm nghĩa tiếng Anh)</summary>{extra}</details>' if extra else ''))
            if i < 6:
                parts.append((VOICE['F'] if i % 2 == 0 else VOICE['M'], tts_text(ja), 1.0))
        intro = f'<p>{NOTE}</p><p>Chặng {n}/{len(STAGES)}: {STAGES[n - 1]}. {len(stage)} mẫu câu, mỗi mẫu có cấu trúc, nghĩa, ví dụ và bản dịch.</p>'
        blocks = [html_block(intro + body),
                  {'t': 'listen', 'title': 'Nghe ví dụ của chặng', 'audio': make_audio('ngu-phap', parts), 'image': None,
                   'situation': 'Nghe các câu ví dụ đầu chặng (giọng máy), đọc lại thành tiếng theo từng câu.',
                   'lines': [f'<strong>{"女" if i % 2 == 0 else "男"}：</strong>{ruby(r[4])}' for i, r in enumerate(stage[:6])],
                   'vi': [r[5] for r in stage[:6]]}]
        for r in order(lid, [r[0] for r in stage])[:5]:
            row = next(x for x in stage if x[0] == r)
            wrong = order(lid + r, sorted(set(pool) - {row[2]}))[:3]
            blocks.append(quiz(lid, f'Mẫu câu <span lang="ja">{by_id[r]["pattern"]}</span> mang nghĩa nào?', row[2], wrong,
                               f'{by_id[r]["pattern"]}: {row[2]}. Ví dụ: {ruby(row[4])}'))
        lessons.append({'id': lid, 'title': f'Mẫu câu N2 chặng {n}: {STAGES[n - 1]}', 'category': 'grammar', 'blocks': blocks})
    return lessons


# ---------- lộ trình ----------
def extra_minutes(lesson):
    return MINUTES[lesson['category']] + (5 if lesson['category'] == 'grammar' else 0)


def build_plan(lessons, vocab, kanji):
    """Mỗi ngày học: 1 bài từ vựng + 1 bài kanji, cộng thêm ngữ pháp/công sở/đọc/nghe rải đều (tối đa EXTRA_CAP phút);
    ôn sau mỗi 6 ngày; cuối khoá: ôn kanji, ôn từ vựng, cách làm bài, đánh giá, thi thử, nghe lại, ôn tổng hợp."""
    total = len(vocab)
    pick = lambda prefix: sorted(i for i in lessons if i.startswith(prefix) and 'danh-gia' not in i)
    wanted = []
    for ids, start, end in ((pick('ngu-phap-n2__'), 0.0, 0.8), (pick('cong-viec-n2__'), 0.02, 0.92),
                            (pick('doc-hieu__n2__'), 0.05, 0.95), (pick('nghe-n2__'), 0.08, 0.95)):
        wanted += [(start + (end - start) * (k + 0.5) / len(ids), lid) for k, lid in enumerate(ids)]
    slots, load_ = [[] for _ in range(total)], [0] * total
    for pos, lid in sorted(wanted):
        want, cost = int(pos * total), extra_minutes(lessons[lid])
        for d in sorted(range(total), key=lambda d: (abs(d - want), d)):
            if load_[d] + cost <= EXTRA_CAP:
                slots[d].append(lid)
                load_[d] += cost
                break
        else:
            raise AssertionError('không xếp được bài ' + lid)

    plan, block, stage = [], [], 1

    def add(phase, title, tasks):
        plan.append({'day': len(plan) + 1, 'phase': phase, 'title': title, 'minutes': 0, 'tasks': tasks})

    def close_block():
        days = [d['day'] for d in block]
        add('core', f'Ôn tập ngày {days[0]}–{days[-1]}', [b3.review(days, [i for d in block for i in b3.lesson_ids(d)])])
        block.clear()

    for n, ((lesson, theme), k) in enumerate(zip(vocab, kanji)):
        for lid in slots[n]:
            m = re.fullmatch(r'ngu-phap-n2__chang-(\d+)', lid)
            stage = int(m[1]) if m else stage
        add('core', f'Chặng {stage}: {STAGES[stage - 1]} · {theme}',
            [{'type': 'lesson', 'id': i} for i in [lesson['id'], k['id'], *slots[n]]])
        block.append(plan[-1])
        if len(block) == 6:
            close_block()
    if block:
        close_block()

    for label, ids, parts, size in (('kanji', [k['id'] for k in kanji], 5, 30), ('từ vựng', [v['id'] for v, _ in vocab], 8, 60)):
        for p in range(parts):
            part = ids[len(ids) * p // parts:len(ids) * (p + 1) // parts]
            add('exam', f'Ôn {label} ({p + 1}/{parts}): {len(part)} bài',
                [b3.review([len(plan) + 1], part, f'Kiểm tra {label} phần {p + 1}/{parts}', size)])
    guide = lambda *names: [{'type': 'lesson', 'id': f'jlpt-n2__cach-lam-phan-{n}'} for n in names]
    add('exam', 'Cách làm bài: chữ - từ vựng và ngữ pháp', guide('chu-tu-vung', 'ngu-phap'))
    add('exam', 'Cách làm bài: đọc hiểu và nghe hiểu', guide('doc-hieu', 'nghe'))
    add('exam', 'Đánh giá giao tiếp công việc N2', [{'type': 'lesson', 'id': 'cong-viec-n2__danh-gia'}])
    add('exam', 'Thi thử N2 số 1', [{'type': 'lesson', 'id': 'jlpt-n2__de-thi-thu-n2-day-du-so-1'}])
    add('exam', 'Nghe lại các bài nghe', [b3.review([len(plan) + 1], pick('nghe-n2__'), 'Nghe lại', 30)])
    add('exam', 'Ôn tổng hợp ngữ pháp', [b3.review([len(plan) + 1], pick('ngu-phap-n2__'), 'Ôn ngữ pháp tổng hợp', 30)])

    for day in plan:
        day['minutes'] = sum(
            (45 if t['days'] == [day['day']] else 30) if t['type'] == 'review' else
            155 if 'day-du' in t['id'] else extra_minutes(lessons[t['id']]) for t in day['tasks'])
    used = [i for d in plan for i in b3.lesson_ids(d)]
    assert len(used) == len(set(used)), 'bài lặp trong lộ trình'
    assert all(i in lessons for i in used), [i for i in used if i not in lessons]
    return plan


def main():
    os.makedirs(OUT + 'lessons', exist_ok=True)
    os.makedirs(AUDIO, exist_ok=True)
    table = hanviet_table()
    themes = vocabulary(table)
    source = load(JLPT + 'grammar/n2.json')
    grammar = bc.rows('grammar.tsv')
    assert {r[0] for r in grammar} == {g['id'] for g in source}, 'ngữ pháp chưa đủ'

    lessons = content_lessons()
    vocab = vocab_lessons(themes)
    all_words = []
    for lesson, _ in vocab:
        lessons[lesson['id']] = lesson
        all_words += [dict(w, lesson=lesson['id']) for w in lesson['blocks'][0]['items']]
    kanji, all_kanji = kanji_lessons(len(vocab), all_words)
    lessons.update({k['id']: k for k in kanji})
    for g in grammar_lessons(grammar, source):
        lessons[g['id']] = g

    plan = build_plan(lessons, vocab, kanji)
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
    write(f'{ROOT}/public/n2/cards.json', bc.cards(lessons.values(), all_words, all_kanji))
    used = {re.search(r'[^/]+$', b['audio'])[0] for l in lessons.values() for b in l['blocks'] if b['t'] == 'listen'}
    for name in os.listdir(AUDIO):
        if name not in used:
            os.remove(AUDIO + name)
    print('bài', len(lessons), 'từ', len(all_words), 'kanji', len(all_kanji), 'ngữ pháp', len(grammar),
          'ngày', len(plan), 'phút core tối đa', max(d['minutes'] for d in plan if d['phase'] == 'core'), 'audio', len(used))


if __name__ == '__main__':
    main()
