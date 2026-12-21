"""Luyện nghe ngắn cuối mỗi bài Minna: nghe một câu ví dụ vừa học rồi chọn nghĩa.

Chỉ dùng câu có sẵn trong chính bài đó nên không đòi hỏi kiến thức chưa dạy.
Audio là giọng máy Kyoko của macOS (lệnh `say`), tạo một lần rồi giữ trong public/<cấp>/audio/.
"""
import hashlib
import os
import re
import shutil
import subprocess

from extra_n5 import _html, _mix

PER_LESSON = 5
EXAMPLE = re.compile(r'<div lang="ja">((?:(?!</?div).)*?)</div>\s*<div>(?:(?!</?div).)*?</div>\s*<div>((?:(?!</?div).)*?)</div>', re.S)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _spoken(h):
    """Chữ đưa cho giọng máy: chỗ có furigana thì đọc theo furigana để không đọc sai kanji."""
    h = re.sub(r'<ruby>(?:(?!</ruby>).)*?<rt>(.*?)</rt></ruby>', r'\1', h, flags=re.S)
    return re.sub(r'<[^>]+>', '', h).replace('…', '。').strip()


def _examples(lesson):
    out, seen = [], set()
    for b in lesson['blocks']:
        if b['t'] != 'html':
            continue
        for ja, vi in EXAMPLE.findall(b['html']):
            ja, vi = ja.strip(), vi.strip()
            text = _spoken(ja)
            if 5 <= len(text) <= 45 and not re.search(r'[A-Za-z〜～＿_→+/／]', text) and vi not in seen:
                seen.add(vi)
                out.append((ja, vi, text))
    return out


def _audio(level, text):
    name = 'drill-' + hashlib.md5(text.encode()).hexdigest()[:12] + '.m4a'
    path = os.path.join(ROOT, 'public', level, 'audio', name)
    if not os.path.exists(path):
        assert shutil.which('say'), f'Thiếu {path}; tạo audio cần macOS (lệnh say)'
        os.makedirs(os.path.dirname(path), exist_ok=True)
        subprocess.run(['say', '-v', 'Kyoko', '-r', '150', '--data-format=aac', '--bit-rate=32000', '-o', path + '.tmp.m4a', text], check=True)
        os.replace(path + '.tmp.m4a', path)  # lỗi giữa chừng không để lại file rỗng được coi là đã có
    return f'/{level}/audio/{name}'


def add_listening(level, lessons):
    for lesson in lessons:
        examples = _examples(lesson)
        assert len(examples) >= 4, (lesson['id'], 'không đủ câu ví dụ để luyện nghe', len(examples))
        # rải đều trong bài để phủ nhiều mẫu câu
        n = min(PER_LESSON, len(examples))
        picked = [examples[i * len(examples) // n] for i in range(n)]
        lesson['blocks'].append(_html(f'<section><h2>Luyện nghe: nghe câu rồi chọn nghĩa</h2><p>Câu lấy từ chính bài này, '
                                      'giọng đọc bằng máy. Nghe trước, chọn xong hãy mở script.</p></section>'))
        for k, (ja, vi, text) in enumerate(picked, 1):
            key = lesson['id'] + text
            wrong = _mix(key, [v for _, v, _ in examples if v != vi])[:3]
            lesson['blocks'] += [
                {'t': 'listen', 'title': f'Nghe câu {k}/{n}', 'audio': _audio(level, text), 'image': None,
                 'situation': '', 'lines': [ja], 'vi': [vi]},
                {'t': 'quiz', 'id': hashlib.md5(('nghe' + key).encode()).hexdigest()[:12], 'q': 'Câu vừa nghe có nghĩa là gì?',
                 'options': [{'html': o, 'correct': o == vi} for o in _mix(key, [vi, *wrong])],
                 'explain': f'<span lang="ja">{ja}</span>: {vi}'},
            ]
