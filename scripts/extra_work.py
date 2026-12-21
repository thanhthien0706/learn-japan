"""Chuỗi bài tiếng Nhật công việc N5, N4 và N3: mẫu câu, hội thoại có audio, đóng vai và bài đánh giá cuối cấp.

Nội dung do trợ lý soạn, cần người biết tiếng Nhật soát lại. 漢字[かな] tạo furigana.
Audio là giọng máy (`say` + `ffmpeg`, cần macOS khi tạo file mới). Người nói “nam” là giọng Kyoko hạ cao độ.
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile

from extra_kanji_n4 import ruby
from extra_n5 import NOTE, _html, _mix

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ME = '私'
MALE = ('課長', '部長', '田中', '林', '店長')
NAMES = {'私': '私[わたし]', '田中': '田中[たなか]', '課長': '課長[かちょう]', '部長': '部長[ぶちょう]', '林': '林[はやし]', '店長': '店長[てんちょう]'}


def _ja(spec):
    out = ruby(spec)
    assert not re.search('[一-龯々]', re.sub(r'<ruby>.*?</ruby>', '', out)), ('thiếu furigana', spec)
    return out


def _spoken(spec):
    spec = re.sub(r'([0-9]) *([一-龯々]+)\[[^\]]+\]', r'\1\2', spec)  # 9時, 3日: để máy tự đọc số kèm đơn vị
    return re.sub(r'[一-龯々]+\[([^\]]+)\]', r'\1', spec)


def _render(level, parts):
    """parts: ('say', người, câu) hoặc ('gap', câu người học sẽ tự nói)."""
    name = 'work-' + hashlib.md5(json.dumps(parts, ensure_ascii=False).encode()).hexdigest()[:12] + '.m4a'
    path = os.path.join(ROOT, 'public', level, 'audio', name)
    if not os.path.exists(path):
        assert shutil.which('say') and shutil.which('ffmpeg'), f'Thiếu {path}; tạo audio cần macOS (say) và ffmpeg'
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with tempfile.TemporaryDirectory() as tmp:
            files = []
            for i, part in enumerate(parts):
                text = part[2] if part[0] == 'say' else part[1]
                raw, wav = os.path.join(tmp, f'{i}.aiff'), os.path.join(tmp, f'{i}.wav')
                subprocess.run(['say', '-v', 'Kyoko', '-r', '150', '-o', raw, _spoken(text)], check=True)
                if part[0] == 'gap':  # khoảng lặng đủ cho người học nói câu của mình
                    seconds = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', raw]))
                    source = ['-f', 'lavfi', '-t', f'{seconds * 1.8 + 1.5:.2f}', '-i', 'anullsrc=r=22050:cl=mono']
                    filters = []
                else:
                    low = part[1] in MALE
                    source = ['-i', raw]
                    filters = ['-af', ('asetrate=22050*0.82,aresample=22050,atempo=1.2195,' if low else 'aresample=22050,') + 'apad=pad_dur=0.6']
                subprocess.run(['ffmpeg', '-v', 'error', *source, *filters, '-ac', '1', '-ar', '22050', wav], check=True)
                files.append(wav)
            listing = os.path.join(tmp, 'list.txt')
            with open(listing, 'w') as f:
                f.writelines(f"file '{w}'\n" for w in files)
            out = os.path.join(tmp, 'out.m4a')
            subprocess.run(['ffmpeg', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', listing, '-c:a', 'aac', '-b:a', '32k', out], check=True)
            shutil.move(out, path)
    return f'/{level}/audio/{name}'


def _listen(level, title, situation, parts, lines):
    return {'t': 'listen', 'title': title, 'audio': _render(level, parts), 'image': None, 'situation': situation,
            'lines': [f'<strong>{_ja(NAMES[who])}：</strong>{_ja(ja)}' for who, ja, _ in lines],
            'vi': [f'{"Bạn" if who == ME else _ja(NAMES[who])}: {vi}' for who, _, vi in lines]}


def _writing(tasks):
    """Đề viết kèm bài mẫu ẩn: người học viết trước rồi mới mở mẫu."""
    out = '<section><h2>Luyện viết</h2><p>Tự viết ra giấy hoặc gõ vào ứng dụng ghi chú trước, sau đó mở bài mẫu để so: đủ lời chào, xưng tên, việc cần nói, lời nhờ.</p>'
    for k, (task, model) in enumerate(tasks, 1):
        lines = ''.join(f'<p lang="ja">{_ja(x)}</p>' for x in model)
        out += f'<h3>Đề {k}</h3><p>{task}</p><details><summary>Bài mẫu</summary>{lines}</details>'
    return _html(out + '</section>')


def _unit(level, slug, title, situation, phrases, dialogue, questions, tips, writing=()):
    lid = f'cong-viec-{level}__{slug}'
    rows = ''.join(f'<tr><td>{_ja(ja)}</td><td>{vi}</td></tr>' for ja, vi in phrases)
    notes = ''.join(f'<li>{_ja(t)}</li>' for t in tips)
    blocks = [_html(f'<p>{NOTE}</p><section><h2>Tình huống</h2><p>{situation}</p></section>'
                    f'<section><h2>Mẫu câu cần thuộc</h2><table><thead><tr><th>Câu</th><th>Nghĩa</th></tr></thead><tbody>{rows}</tbody></table>'
                    f'<h3>Lưu ý ở công ty Nhật</h3><ul>{notes}</ul></section><section><h2>Hội thoại</h2><p>Nghe 2 lần trước khi mở script.</p></section>'),
              _listen(level, 'Hội thoại', '', [('say', who, ja) for who, ja, _ in dialogue], dialogue)]
    for k, (q, options, explain) in enumerate(questions):
        quiz = {'t': 'quiz', 'id': hashlib.md5((lid + q).encode()).hexdigest()[:12], 'q': q, 'explain': _ja(explain),
                'options': [{'html': _ja(o), 'correct': o == options[0]} for o in _mix(q, options)]}
        if k:  # chỉ câu đầu đứng ngay sau audio nên mới ôn lại được cùng bài nghe
            quiz['context'] = True
        blocks.append(quiz)
    blocks += [_html('<section><h2>Đóng vai</h2><p>Bạn đóng vai <strong><ruby>私<rt>わたし</rt></ruby></strong>. Audio chỉ đọc lời người kia và chừa khoảng lặng: '
                     'hãy tự nói lượt của mình trong khoảng đó. Xong thì mở script để so.</p></section>'),
               _listen(level, 'Đóng vai: bạn nói lượt của mình', '',
                       [('gap', ja) if who == ME else ('say', who, ja) for who, ja, _ in dialogue], dialogue)]
    if writing:
        blocks.append(_writing(writing))
    return {'id': lid, 'title': f'Công việc {level.upper()}: {title}', 'category': 'work', 'blocks': blocks}


def _assessment(level, cases):
    blocks = [_html(f'<p>{NOTE}</p><section><h2>Cách làm</h2><p>Mỗi tình huống: đọc yêu cầu, bấm phát, nghe lời người kia rồi nói ngay trong khoảng lặng. '
                    'Bấm “Nhại theo” để ghi âm câu trả lời của bạn và nghe lại. Chỉ mở script sau khi đã nói.</p>'
                    '<h3>Tự chấm mỗi tình huống (0–2 điểm cho từng mục)</h3><ul><li>Nói được ngay, không nhìn chữ.</li>'
                    '<li>Đủ ý như câu mẫu (không cần giống từng chữ).</li><li>Dùng thể lịch sự です / ます hoặc kính ngữ phù hợp.</li></ul>'
                    f'<p><strong>Đạt:</strong> từ {len(cases) * 4}/{len(cases) * 6} điểm và không tình huống nào 0 điểm. '
                    'Nếu có người Nhật hoặc giáo viên nghe giúp thì kết quả đáng tin hơn tự chấm.</p></section>')]
    for k, (task, who, prompt, prompt_vi, answer, answer_vi) in enumerate(cases, 1):
        blocks.append(_listen(level, f'Tình huống {k}/{len(cases)}', task, [('say', who, prompt), ('gap', answer)],
                              [(who, prompt, prompt_vi), (ME, answer, answer_vi)]))
    return {'id': f'cong-viec-{level}__danh-gia', 'title': f'Đánh giá giao tiếp công việc {level.upper()}', 'category': 'work', 'blocks': blocks}


def lessons(level):
    data = __import__(f'extra_work_{level}')
    writing = getattr(data, 'WRITING', {})
    return [_unit(level, *u, writing=writing.get(u[0], ())) for u in data.UNITS] + [_assessment(level, data.ASSESSMENT)]
