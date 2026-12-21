#!/usr/bin/env python3
"""Chuyển tài liệu nihongofree-<cấp>/ thành dữ liệu JSON cho web. Chạy: python3 scripts/build_data.py [n5|n4|n3]"""
import glob, hashlib, html, json, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dom import N, load
import plan as plan_n5
import plan_n4
import plan_n3
import extra_kanji_n4
import extra_n5
import extra_n5_them
import extra_n4
import extra_listen
import extra_furigana
import extra_intro
import extra_work
import only_openjlpt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEVEL = sys.argv[1] if len(sys.argv) > 1 else 'n5'
assert LEVEL in ('n5', 'n4', 'n3'), LEVEL
SRC = os.path.join(ROOT, 'nihongofree-' + LEVEL)
OUT = os.path.join(ROOT, 'src/data/' + LEVEL)
PUB = os.path.join(ROOT, 'public/' + LEVEL)

# Trang mục lục / trang công cụ chỉ chạy bằng JavaScript của web gốc: không có nội dung học riêng.
SKIP = {'bang-chu-cai-tieng-nhat', 'hiragana', 'katakana'} | {
    f'{LEVEL}'.join(p) for p in (('jlpt-', ''), ('jlpt-', '__luyen-nghe'), ('doc-hieu__', ''), ('kanji-', ''),
                                  ('ngu-phap-', ''), ('tu-vung-', ''), ('luyen-kanji__', ''))}
ALLOWED = {'p', 'h2', 'h3', 'h4', 'ul', 'ol', 'li', 'table', 'thead', 'tbody', 'tr', 'th', 'td', 'strong', 'b', 'em', 'i',
           'u', 'code', 'ruby', 'rt', 'rp', 'br', 'div', 'span', 'section', 'img', 'a', 'details', 'summary', 'small',
           'figure', 'figcaption', 'dl', 'dt', 'dd', 'blockquote', 'hr', 'mark', 'sup', 'sub'}
DROP_TAGS = {'script', 'style', 'svg', 'nav', 'form', 'input', 'select', 'textarea', 'iframe', 'h1', 'noscript', 'label'}
DROP_CLASSES = {'article-meta-bar', 'controls-toolbar', 'toc-box', 'breadcrumb', 'nhf-quiz-feedback', 'nfls-btns',
                'nfls-track', 'article-social-share-box', 'nf-guide-links', 'nvw-bar', 'nfs-dl', 'nhf-related-box', 'nfl'}
# Lỗi của trang gốc: đáp án sai trùng y hệt đáp án đúng -> thay bằng phương án nhiễu khác
SOURCE_FIXES = {('jlpt-n3__de-thi-thu-n3-so-1', '変更'): '変向', ('jlpt-n3__de-thi-thu-n3-so-1', '確認'): '確任'}
DROP_IDS = {'hoc-tiep', 'tai-pdf', 'nguon-tham-khao-gia-dinh'}


def elements(n):
    return [k for k in n.c if isinstance(k, N)]


def squash(s):
    return re.sub(r'\s+', ' ', s).strip()


def dropped(n):
    # mục "cong-cu-*" là công cụ tương tác chỉ chạy bằng JavaScript của web gốc
    return bool(set(n.cls()) & DROP_CLASSES) or n.a.get('id') in DROP_IDS or (n.a.get('id') or '').startswith(('cong-cu', 'nguon-tham-khao'))


def speak_text(n):
    m = re.search(r"(?:nihongoSpeak|nfClip)\((?:\d+,\s*)?'((?:[^'\\]|\\.)*)'", n.a.get('onclick') or '')
    return m.group(1) if m else None


def reading(n):
    """Cách đọc kana của một đoạn có ruby."""
    out = []
    for k in n.c:
        if isinstance(k, str):
            out.append(k)
        elif k.tag == 'ruby':
            rt = ''.join(x.c[0] for x in k.c if isinstance(x, N) and x.tag == 'rt' and x.c)
            out.append(rt)
        elif k.tag not in ('rt', 'rp'):
            out.append(reading(k))
    return ''.join(out)


class Page:
    def __init__(self, pid, ids):
        self.id, self.ids = pid, ids
        root = load(os.path.join(SRC, 'trang', pid + '.html'))
        self.main = root.one(cls='entry-content') or root
        h1 = root.one('h1')
        self.title = squash(h1.text()) if h1 else pid
        clips = [n for n in root.walk() if n.a.get('id') == 'nf-clips']
        self.clip_audio = clips[0].a['data-audio'].split('/')[-1] if clips else None
        self.clips = json.loads(clips[0].a['data-clips']) if clips else []
        self.blocks, self.buf, self.words = [], [], []

    # ---- HTML an toàn ----
    def attrs(self, n):
        out = {}
        if n.a.get('id'): out['id'] = n.a['id']
        keep = [c for c in n.cls() if c.startswith(('nhf-', 'nfs-', 'nfc-', 'nfh-', 'nkl-', 'nfs-', 'quick-', 'concept', 'reading-', 'romaji', 'nfls-', 'nfw-'))]
        if keep: out['class'] = ' '.join(keep)
        if n.a.get('lang') == 'ja': out['lang'] = 'ja'
        for k in ('colspan', 'rowspan'):
            if (n.a.get(k) or '').isdigit(): out[k] = n.a[k]
        if n.tag == 'details' and 'open' in n.a: out['open'] = ''
        if n.tag == 'img':
            name = (n.a.get('src') or '').split('/')[-1]
            out.update(src=f'/{LEVEL}/img/' + name, alt=n.a.get('alt') or '', loading='lazy')
        if n.tag == 'a':
            href = n.a.get('href') or ''
            m = re.match(r'([\w\-]+)\.html(#.*)?$', href)
            if href.startswith('#'): out['href'] = href
            elif m and m.group(1) in self.ids: out['href'] = f'/courses/{LEVEL}/library/' + m.group(1)
        return out

    def render(self, n):
        if isinstance(n, str):
            return html.escape(n, quote=False)
        if n.tag == 'button':
            say = speak_text(n)
            if not say: return ''
            m = re.search(r'nfClip\((\d+)', n.a.get('onclick') or '')
            clip = ''
            if m and self.clip_audio and int(m.group(1)) < len(self.clips):
                s, d = self.clips[int(m.group(1))]
                clip = f' data-audio="/{LEVEL}/audio/{self.clip_audio}" data-start="{s}" data-dur="{d}"'
            return f'<button type="button" class="say" data-say="{html.escape(say)}"{clip} aria-label="Nghe phát âm">Nghe</button>'
        if n.tag == 'img' and not os.path.exists(os.path.join(SRC, 'assets/img', (n.a.get('src') or '').split('/')[-1])):
            return ''
        if n.tag in DROP_TAGS or dropped(n):
            return ''
        if n.tag in ('p', 'li') and self.only_dead_links(n):
            return ''
        inner = ''.join(self.render(k) for k in n.c)
        if n.tag in ('ul', 'ol') and not inner.strip():
            return ''
        if n.tag not in ALLOWED:
            return inner
        a = self.attrs(n)
        if n.tag == 'a' and 'href' not in a:
            return inner
        attr = ''.join(f' {k}="{html.escape(v)}"' for k, v in a.items())
        if n.tag in ('br', 'img', 'hr'):
            return f'<{n.tag}{attr}>'
        return f'<{n.tag}{attr}>{inner}</{n.tag}>'

    def only_dead_links(self, n):
        """Đoạn chỉ là lời mời bấm sang trang web gốc: gỡ link thì còn chữ chết."""
        dead = [a for a in n.all('a') if 'href' not in self.attrs(a)]
        if not dead or n.all('img'): return False
        return len(squash(n.text())) - sum(len(squash(a.text())) for a in dead) <= 5

    def inner(self, n):
        return squash(''.join(self.render(k) for k in n.c)) if n else ''

    def flush(self):
        h = ''.join(self.buf).strip()
        if re.sub(r'<[^>]+>|\s', '', h) or '<img' in h or ' id="' in h:
            self.blocks.append({'t': 'html', 'html': h})
        self.buf = []

    def add(self, block):
        self.flush()
        self.blocks.append(block)

    # ---- Khối đặc biệt ----
    def quiz(self, n):
        q = n.one(cls='nhf-quiz-question')
        num = q.one('strong')
        if num: q.c.remove(num)
        opts, why = [], ''
        for b in n.all(cls='nhf-quiz-opt'):
            m = re.match(r'window\.selectQuizOpt\(this,\s*(?:true|false),\s*(".*")\)\s*;?$', b.a.get('onclick') or '', re.S)
            explain = ''
            if m:
                try: explain = json.loads(m.group(1))
                except ValueError: explain = m.group(1)[1:-1]
            correct = b.a.get('data-correct') == 'true'
            if correct: why = explain
            label = re.sub(r'^\s*(?:[A-D]|[1-4])[.．]\s*', '', ''.join(self.render(k) for k in b.c))
            label = re.sub(r'^(<span[^>]*>)\s*[1-4][.．]\s*', r'\1', label)
            opts.append({'html': squash(label), 'correct': correct})
        assert opts and sum(o['correct'] for o in opts) == 1, (self.id, self.inner(q))
        right = next(o['html'] for o in opts if o['correct'])
        for o in opts:
            if not o['correct'] and o['html'] == right:
                text = re.sub(r'<[^>]+>', '', right)
                o['html'] = right.replace(text, SOURCE_FIXES[(self.id, text)])
        assert len({o['html'] for o in opts}) == len(opts), (self.id, 'đáp án trùng', self.inner(q))
        qid = hashlib.md5((self.id + self.inner(q) + ''.join(o['html'] for o in opts)).encode()).hexdigest()[:12]
        self.add({'t': 'quiz', 'id': qid, 'q': self.inner(q), 'options': opts, 'explain': why})

    def listen(self, n):
        btn = [b for b in n.all('button') if b.a.get('data-audio')][0]
        quiz = n.one(cls='nhf-quiz-card')
        script = n.one(cls='nfls-script')
        lines = [self.inner(li) for li in script.all('li')] if script else []
        vi = [self.inner(p) for p in script.one(cls='nfls-vi').all('p')] if script and script.one(cls='nfls-vi') else []
        img = n.one('img')
        head, sit = n.one('h3'), n.one(cls='nfls-sit')
        self.add({'t': 'listen', 'title': squash(head.text()) if head else 'Bài nghe',
                  'audio': f'/{LEVEL}/audio/' + btn.a['data-audio'].split('/')[-1],
                  'image': self.attrs(img) if img else None,
                  'situation': self.inner(sit), 'lines': lines, 'vi': vi})
        if quiz: self.quiz(quiz)

    def word_list(self, n):
        items = []
        for li in n.all('li', 'nfw-item'):
            jp = li.one(cls='nfw-jp')
            ex = li.one(cls='nfw-ex')
            ja = ([s for s in elements(ex) if s.a.get('lang') == 'ja'] or [None])[0] if ex else None
            vi = ex.one(cls='nfw-vi') if ex else None
            note = ex.one(cls='nfw-note') if ex else None
            chips = [squash(c.text()) for c in li.all(cls='nfw-chip')]
            hv = [c for c in chips if re.fullmatch(r'[^\u3040-\u30ff]+', c) and c.upper() == c]
            items.append({'jp': self.inner(jp), 'word': squash(jp.text()), 'reading': squash(reading(jp)),
                          'hanviet': hv[0] if hv else '', 'tags': [c for c in chips if c not in hv],
                          'meaning': squash(li.one(cls='nfw-m').text()), 'example': self.inner(ja),
                          'exampleVi': squash(vi.text()) if vi else '', 'note': self.inner(note)})
        self.words += items
        self.add({'t': 'words', 'items': items})

    def table_words(self):
        for tb in self.main.all('table'):
            heads = [squash(t.text()) for t in tb.all('th')]
            def col(*keys):
                return next((i for i, h in enumerate(heads) if any(k in h for k in keys)), None)
            wi, mi = col('Kanji', 'Từ vựng'), col('Nghĩa', 'nghĩa')
            if wi is None or mi is None: continue
            ri, hi = col('Hiragana'), col('Hán Việt')
            for tr in tb.all('tr'):
                td = [c for c in elements(tr) if c.tag == 'td']
                if len(td) != len(heads): continue
                word = squash(td[wi].text())
                self.words.append({'jp': self.inner(td[wi]), 'word': word,
                                   'reading': squash(td[ri].text() if ri is not None else reading(td[wi])),
                                   'hanviet': squash(td[hi].text()) if hi is not None else '', 'tags': [],
                                   'meaning': squash(td[mi].text()), 'example': '', 'exampleVi': '', 'note': ''})

    def word_cards(self, n):
        """Danh sách từ dạng thẻ (từ, nghĩa, ví dụ, cụm đi kèm), khác với thẻ kanji cùng lớp nvw-words."""
        items = []
        for li in [x for x in n.all('li', 'nvw-card') if x.all(cls='nvw-word')]:
            jp, ex = li.one(cls='nvw-word'), li.one(cls='nvw-ex')
            parts = [f"{self.inner(c.one(cls='nvw-jp'))}: {squash(c.one(cls='nvw-colm').text())}" for c in li.all(cls='nvw-col')]
            extra = li.one(cls='nvw-note')
            if extra: parts.append(squash(extra.text()).removeprefix('Ghi chú').strip())
            note = ' · '.join(parts)
            hv = li.one(cls='nvw-tag-hv')
            items.append({'jp': self.inner(jp), 'word': squash(jp.text()), 'reading': squash(reading(jp)),
                          'hanviet': squash(hv.text()).removeprefix('Hán Việt:').strip() if hv else '', 'tags': [],
                          'meaning': squash(li.one(cls='nvw-mean').text()), 'example': self.inner(ex.one(cls='nvw-jp')) if ex else '',
                          'exampleVi': squash(ex.one(cls='nvw-tr').text()) if ex else '', 'note': note})
        self.words += items
        self.add({'t': 'words', 'items': items})

    def kanji_card(self, li):
        def chips(dt):
            dl = li.one('dl')
            kids = elements(dl)
            for i, k in enumerate(kids):
                if k.tag == 'dt' and squash(k.text()) == dt:
                    return [squash(c.text()) for c in kids[i + 1].all(cls='nkl-chip')]
            return []
        hv = li.one(cls='nkl-hv')
        mean = li.one(cls='nkl-mean')
        notes = {}
        for p in li.one(cls='nkl-notes').all('p'):
            b = p.one('b')
            key = squash(b.text()); p.c.remove(b)
            notes[key] = squash(p.text())
        return {'char': squash(li.one(cls='nkl-sq').text()), 'strokes': squash(li.one(cls='nkl-sc').text()),
                'hanviet': squash(hv.text()), 'meaning': squash(mean.text()[len(hv.text()):]),
                'on': chips('On'), 'kun': chips('Kun'),
                'words': [{'jp': self.inner(w.one(cls='nkl-w')), 'meaning': squash(w.one(cls='nkl-wm').text())}
                          for w in li.one(cls='nkl-words').all('li')],
                'notes': notes, 'lesson': self.id}

    def walk(self, n):
        for k in n.c:
            if isinstance(k, str):
                self.buf.append(self.render(k)); continue
            c = set(k.cls())
            if k.tag in DROP_TAGS or dropped(k): continue
            if 'nfls-box' in c: self.listen(k)
            elif 'nhf-quiz-card' in c: self.quiz(k)
            elif 'nfw-list' in c and k.all(cls='nfw-jp'): self.word_list(k)
            elif 'nvw-words' in c and k.all(cls='nvw-word') and not k.all(cls='nkl-card'): self.word_cards(k)
            elif 'nvw-words' in c:
                self.add({'t': 'kanji', 'items': [self.kanji_card(li) for li in k.all('li', 'nkl-card')]})
            elif k.all(cls='nhf-quiz-card') or k.all(cls='nfls-box') or k.all(cls='nfw-jp') or k.all(cls='nvw-words'):
                if k.a.get('id'):  # giữ điểm neo cho link trong bài
                    self.buf.append(f'<span id="{html.escape(k.a["id"])}"></span>')
                self.walk(k)  # hộp bọc ngoài: đi vào trong để giữ đúng thứ tự
            else:
                self.buf.append(self.render(k))

    def build(self):
        self.table_words()
        self.walk(self.main)
        self.flush()
        return {'id': self.id, 'title': self.title, 'category': category(self.id), 'blocks': self.blocks}


def category(pid):
    if pid.startswith('tu-vung'): return 'vocab'
    if pid.startswith(('ngu-phap', 'minna', 'tai-lieu')): return 'grammar'
    if pid.startswith('kanji'): return 'kanji'
    if pid.startswith('doc-hieu'): return 'reading'
    if 'luyen-nghe' in pid: return 'listening'
    if 'de-thi-thu' in pid: return 'mock'
    return 'guide'


def minna_lessons():
    """Tách trang tổng hợp 95 mẫu ngữ pháp thành 25 bài Minna."""
    pid = 'ngu-phap-n5__tong-hop-ngu-phap-n5'
    page = Page(pid, set())
    out = {}
    for sec in page.main.all('section'):
        groups = []
        for k in elements(sec):
            m = re.fullmatch(r'bai-(\d+)', k.a.get('id') or '')
            if k.tag == 'h3' and m: groups.append((int(m.group(1)), k, []))
            elif groups: groups[-1][2].append(k)
        for num, head, body in groups:
            p = Page(pid, set())
            wrap = N('div'); wrap.c = body
            p.walk(wrap); p.flush()
            out[num] = {'id': f'minna-{num}', 'title': 'Ngữ pháp Minna ' + squash(head.text()),
                        'category': 'grammar', 'blocks': p.blocks}
    assert sorted(out) == list(range(1, 26)), sorted(out)
    return out


def grammar_units_n3():
    """Tách trang tổng hợp 103 mẫu (13 nhóm) thành 16 bài vừa một buổi; nhóm dài chia đôi."""
    pid = 'ngu-phap-n3__tong-hop-ngu-phap-n3'
    page = Page(pid, set())
    out = []
    groups = [s for s in page.main.all('section') if (s.a.get('id') or '').startswith('nhom-')]
    for sec in groups:
        name = re.sub(r'^Nhóm \d+:\s*|\s*\(.*$', '', squash(sec.one('h2').text()))
        points = sec.all(cls='nfs-pt')
        parts = 2 if len(points) >= 10 else 1
        size = -(-len(points) // parts)
        for k in range(parts):
            p = Page(pid, set())
            wrap = N('div'); wrap.c = points[k * size:(k + 1) * size]
            p.walk(wrap); p.flush()
            num = len(out) + 1
            title = f'Mẫu câu N3 chặng {num}: {name}' + (f' ({k + 1}/{parts})' if parts > 1 else '')
            out.append({'id': f'ngu-phap-n3__nhom-{num:02d}', 'title': title, 'category': 'grammar', 'blocks': p.blocks})
    assert len(out) == 16 and sum(len(s.all(cls='nfs-pt')) for s in groups) == 103, len(out)
    return out


def write(path, data):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, separators=(',', ':'))


def build_cards(lessons, words, kanji):
    """Dữ liệu cho ôn tập ngắt quãng: từ (gộp trùng), kanji, câu trắc nghiệm kèm bài nghe."""
    merged = {}
    for w in words:
        key = re.sub(r'\s', '', w['word']) + '|' + re.sub(r'\s', '', w['reading'])
        card = merged.setdefault(key, {**{k: w[k] for k in ('jp', 'word', 'reading', 'hanviet', 'meaning', 'example', 'exampleVi')},
                                       'key': key, 'lessons': []})
        if w['lesson'] not in card['lessons']:
            card['lessons'].append(w['lesson'])
        for k in ('hanviet', 'example', 'exampleVi'):
            card[k] = card[k] or w[k]
    quizzes = []
    for l in lessons:
        exam = any(b['t'] == 'section' for b in l['blocks'])  # câu nghe của đề đầy đủ đã có ở đề luyện nghe
        for i, b in enumerate(l['blocks']):
            if b['t'] == 'quiz' and not b.get('context'):
                prev = l['blocks'][i - 1] if i else None
                if exam and prev and prev['t'] == 'listen':
                    continue
                quizzes.append({'lesson': l['id'], 'quiz': b, 'listen': prev if prev and prev['t'] == 'listen' else None})
    return {'words': list(merged.values()), 'kanji': kanji, 'quizzes': quizzes}


def main():
    names = sorted(os.path.basename(f)[:-5] for f in glob.glob(SRC + '/trang/*.html'))
    ids = set(names) - SKIP
    shutil.rmtree(os.path.join(OUT, 'lessons'), ignore_errors=True)
    os.makedirs(os.path.join(OUT, 'lessons'))
    lessons, words, kanji = [], [], []
    for pid in sorted(ids):
        p = Page(pid, ids)
        lessons.append(p.build())
        words += [dict(w, lesson=pid) for w in p.words]
        for b in p.blocks:
            if b['t'] == 'kanji': kanji += b['items']
    if LEVEL == 'n5':
        minna = minna_lessons()
        extra_n5.add_exercises(minna)
        extra_n5.add_words(lessons, words)
        extra_n5_them.add(minna, words)
        lessons += [v for _, v in sorted(minna.items())]
        extra_listen.add_listening(LEVEL, minna.values())
        lessons += extra_n4.mock_lessons('n5', lessons, extra_n5.mock_lessons())
    if LEVEL == 'n4':  # 23 kanji có trong bảng 150 kanji nhưng chưa có bài: soạn bổ sung
        extra = extra_kanji_n4.lessons()
        lessons += extra
        kanji += [k for l in extra for b in l['blocks'] if b['t'] == 'kanji' for k in b['items']]
        extra_listen.add_listening(LEVEL, [l for l in lessons if l['id'].startswith('ngu-phap-minna-no-nihongo-bai-')])
        lessons += extra_n4.mock_lessons('n4', lessons, extra_n4.text_mocks())
    if LEVEL == 'n3':
        units = grammar_units_n3()
        extra_listen.add_listening(LEVEL, units)
        lessons += units
        lessons += extra_n4.mock_lessons('n3', lessons, extra_n4.text_mocks_n3(), extra_n4.quick_pairs())
    lessons += extra_work.lessons(LEVEL)
    if LEVEL == 'n5':
        lessons.append(extra_intro.lesson())
    words, kanji = only_openjlpt.apply(lessons, words, kanji)
    # chữ đã học: kanji và từ vựng của cấp này cùng các cấp trước
    known_words, known_kanji = list(words), list(kanji)
    for earlier in {'n4': ('n5',), 'n3': ('n5', 'n4')}.get(LEVEL, ()):
        for name, target in (('vocab', known_words), ('kanji', known_kanji)):
            with open(os.path.join(ROOT, 'src/data', earlier, name + '.json'), encoding='utf-8') as f:
                target += json.load(f)
    # từ bổ sung chỉ là một dòng trong danh sách từ, chưa đủ để coi từng chữ Hán của nó là đã học
    known_words = [w for w in known_words
                   if not (w.get('lesson', '').startswith('minna-') and w['word'] in extra_n5_them.ADDED)]
    extra_furigana.add_furigana([l for l in lessons if any(b['t'] == 'section' for b in l['blocks'])], known_words, known_kanji)
    for l in lessons:
        write(os.path.join(OUT, 'lessons', l['id'] + '.json'), l)
    write(os.path.join(OUT, 'index.json'), [
        {'id': l['id'], 'title': l['title'], 'category': l['category'],
         'quizzes': sum(b['t'] == 'quiz' for b in l['blocks']),
         'listens': sum(b['t'] == 'listen' for b in l['blocks'])} for l in lessons])
    write(os.path.join(OUT, 'vocab.json'), words)
    write(os.path.join(OUT, 'kanji.json'), kanji)
    os.makedirs(PUB, exist_ok=True)
    write(os.path.join(PUB, 'cards.json'), build_cards(lessons, words, kanji))
    plan = {'n5': plan_n5, 'n4': plan_n4, 'n3': plan_n3}[LEVEL].build_plan(lessons)
    write(os.path.join(OUT, 'plan.json'), plan)
    print('days', len(plan), 'phút tối đa', max(d['minutes'] for d in plan))
    for sub, src in (('audio', 'assets/audio'), ('img', 'assets/img'), ('pdf', 'pdf')):
        shutil.copytree(os.path.join(SRC, src), os.path.join(PUB, sub), dirs_exist_ok=True)

    print('lessons', len(lessons), 'words', len(words), 'kanji', len(kanji))
    for t in ('quiz', 'listen', 'words', 'kanji', 'html'):
        print(t, sum(b['t'] == t for l in lessons for b in l['blocks']))
    empty = [l['id'] for l in lessons if sum(len(json.dumps(b)) for b in l['blocks']) < 1500]
    print('gần rỗng:', empty)
    missing = sorted({a for l in lessons for a in re.findall(rf'/{LEVEL}/(?:audio|img)/[^"\\\s]+', json.dumps(l)) if not os.path.exists(ROOT + '/public' + a)})
    print('file thiếu:', missing)


if __name__ == '__main__':
    main()
