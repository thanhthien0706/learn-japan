"""Lộ trình N5 theo ngày. Thứ tự: kana → 25 bài Minna (kèm từ vựng, kanji, đọc, nghe) → luyện đề."""

REVIEW_EVERY = 6  # sau 6 ngày học có 1 ngày ôn tập

H, K = 'hiragana', 'katakana'
KANA_DAYS = [
    ('Hiragana: hàng A và Ka', [(H, ['a', 'ka'])]),
    ('Hiragana: hàng Sa và Ta', [(H, ['sa', 'ta'])]),
    ('Hiragana: hàng Na và Ha', [(H, ['na', 'ha'])]),
    ('Hiragana: hàng Ma, Ya, Ra, Wa và N', [(H, ['ma', 'ya', 'ra', 'wa'])]),
    ('Âm đục và âm bán đục', [(H, ['ga', 'za', 'da', 'ba', 'pa'])]),
    ('Âm ghép, âm ngắt và trường âm', [(H, ['yoon'])]),
    ('Katakana: hàng A, Ka và Sa', [(K, ['a', 'ka', 'sa'])]),
    ('Katakana: hàng Ta, Na và Ha', [(K, ['ta', 'na', 'ha'])]),
    ('Katakana: hàng Ma, Ya, Ra, Wa và N', [(K, ['ma', 'ya', 'ra', 'wa'])]),
    ('Katakana: âm đục, âm ghép', [(K, ['ga', 'za', 'da', 'ba', 'pa', 'yoon'])]),
]

# Viết tắt tiền tố tên trang
PREFIX = {'v': 'tu-vung-n5__', 'g': 'ngu-phap-n5__', 'd': 'doc-hieu__n5__', 'k': 'kanji-n5__', 'j': 'jlpt-n5__',
          'n': 'jlpt-n5__luyen-nghe__'}

# (bài Minna, [ngày A], [ngày B])
MINNA = [
    (1, 'v:chao-hoi-giao-tiep', 'v:con-nguoi-nghe-nghiep k:bai-1-so-dem'),
    (2, 'v:tu-de-hoi-ko-so-a-do', 'v:do-vat-trong-phong v:truong-hoc'),
    (3, 'g:tu-de-hoi-nan-dare-itsu', 'v:dia-diem v:so-dem-tien'),
    (4, 'g:cach-chia-the-masu', 'v:thoi-gian k:bai-2-ngay-thang'),
    (5, 'v:giao-thong', 'v:ngay-thang-mua k:bai-3-thoi-gian d:mot-ngay-cua-toi'),
    (6, 'g:cach-dung-tro-tu-wo g:masenka-mashou-moi-ru', 'v:dong-tu-hang-ngay v:do-an-do-uong'),
    (7, 'g:cach-dung-tro-tu-ni', 'v:gia-dinh d:tin-nhan-hen-gio'),
    (8, 'v:tinh-tu-i', 'v:tinh-tu-na k:bai-9-tinh-tu'),
    (9, 'g:kara-va-ga-noi-cau g:totemo-amari-zenzen-muc-do', 'v:so-thich-giai-tri d:email-cua-thay-giao'),
    (10, 'g:arimasu-va-imasu', 'v:nha-cua v:vi-tri-phuong-huong k:bai-5-phuong-huong'),
    (11, 'g:tro-tu-mo-to-ya-kara-made', 'v:mua-sam-an-uong d:thuc-don-buoi-trua'),
    (12, 'g:tinh-tu-qua-khu-va-phu-dinh g:so-sanh-yori-hou-ichiban', 'v:thoi-tiet-thien-nhien k:bai-6-thien-nhien d:nhat-ky-chu-nhat'),
    (13, 'g:muon-lam-gi-tai-desu-hoshii g:tai-va-hoshii-nguoi-thu-ba', 'v:trang-tu-tan-suat d:chuyen-di-kyoto'),
    (14, 'g:cach-chia-dong-tu-the-te g:te-kudasai-va-mashou', 'v:dong-tu-phan-2 v:hoi-duong-chi-duong g:te-imasu-dang-lam-va-trang-thai'),
    (15, 'g:te-mo-ii-va-te-wa-ikenai', 'v:co-the-suc-khoe k:bai-4-con-nguoi d:gia-dinh-toi'),
    (16, 'g:ni-va-de-khac-nhau', 'v:quan-ao-mau-sac v:dong-vat k:bai-7-truong-hoc-noi-chon'),
    (17, 'g:cach-chia-the-nai g:nakereba-narimasen-va-hou-ga-ii', 'd:lich-do-rac d:thong-bao-thu-vien'),
    (18, 'g:cach-chia-the-tu-dien g:mae-ni-te-kara-ato-de', 'k:bai-8-dong-tu d:lop-hoc-tieng-nhat-mien-phi'),
    (19, 'g:cach-chia-the-ta g:ta-koto-ga-arimasu-va-tari', 'd:lich-hoc-tieng-nhat d:nguoi-ban-nhat-dau-tien'),
    (20, 'g:bang-chia-dong-tu-n5', 'g:bai-tap-chia-the d:tin-nhan-hen-gap'),
    (21, 'g:to-omoimasu-va-to-iimasu j:cach-lam-phan-nghe-n5', 'n:mondai-1-kadai-rikai d:bang-gio-tau-dien d:may-ban-ve-tu-dong'),
    (22, 'g:wa-va-ga-khac-nhau', 'n:mondai-2-pointo-rikai d:thuc-don-nha-hang d:to-roi-sieu-thi'),
    (23, '', 'n:mondai-3-hatsuwa-hyougen d:thong-bao-nghi-tet-phong-kham d:lich-hoat-dong-ho-boi-quan'),
    (24, '', 'n:mondai-4-sokuji-outou d:tin-nhan-nho-mua-do-sieu-thi d:thong-bao-kiem-tra-nuoc-chung-cu'),
    (25, '', 'n:de-so-1'),
]

EXAM_DAYS = [
    ('Cách làm phần chữ và từ vựng', 'j:cach-lam-phan-chu-tu-vung-n5 k:100-kanji-n5'),
    ('Cách làm phần ngữ pháp, rà 95 mẫu câu', 'j:cach-lam-phan-ngu-phap-n5 g:tong-hop-ngu-phap-n5'),
    ('Cách làm đọc hiểu và chia thời gian', 'j:cach-lam-phan-doc-hieu-n5 chien-thuat-phan-bo-thoi-gian-thi-jlpt-n5-n1-bang-dem-phut-chi-tiet'),
    ('Thi thử số 1', 'j:de-thi-thu-n5-so-1 n:de-so-2'),
    ('Luyện nghe: đề 3', 'n:de-so-3'),
    ('Thi thử số 2', 'j:de-thi-thu-n5-so-2 n:de-so-4'),
    ('Luyện nghe: đề 5', 'n:de-so-5'),
    ('Thi thử số 3', 'j:de-thi-thu-n5-so-3 n:de-so-6'),
    ('Luyện nghe: đề 7', 'n:de-so-7'),
    ('Thi thử số 4', 'j:de-thi-thu-n5-so-4 n:de-so-8'),
    ('Tuần cuối trước kỳ thi', 'j:on-thi-tuan-cuoi'),
    ('Thi thử số 5 (tổng duyệt)', 'j:de-thi-thu-n5-so-5 n:de-so-9'),
]

# Trang tham khảo (kế hoạch khác, giới thiệu sách): chỉ nằm trong thư viện
LIBRARY_ONLY = {'jlpt-n5__on-thi-n5-8-tuan', 'jlpt-n5__thu-thach-60-ngay', 'ke-hoach-tu-hoc-jlpt-n5-12-tuan',
                'lo-trinh-on-n5-6-thang-thi-thang-7-2027', 'lo-trinh-mua-sach-tiet-kiem-n5-den-n4',
                'sach-luyen-thi-jlpt-n5-theo-ky-nang', 'sach-kanji-n5-n4-de-tu-hoc',
                'tai-lieu-50-bai-ngu-phap-minna-no-nihongo-n5-pdf'}

MINUTES = {'vocab': 20, 'grammar': 20, 'kanji': 30, 'reading': 10, 'listening': 20, 'mock': 25, 'guide': 10}


def pid(token):
    if ':' not in token:
        return token
    p, rest = token.split(':', 1)
    return PREFIX[p] + rest


def build_plan(lessons):
    by_id = {l['id']: l for l in lessons}

    def lesson_tasks(ids):
        return [{'type': 'lesson', 'id': i} for i in ids]

    learning = []  # (phase, title, tasks)
    for n, (title, groups) in enumerate(KANA_DAYS):
        learning.append(('kana', title, [{'type': 'kana', 'script': s, 'groups': g} for s, g in groups]))
    for num, a, b in MINNA:
        name = by_id[f'minna-{num}']['title'].split(': ', 1)[1]
        learning.append(('core', f'Minna bài {num}: {name}', lesson_tasks([f'minna-{num}'] + [pid(t) for t in a.split()])))
        ids = [pid(t) for t in b.split()]
        learning.append(('core', f'Minna bài {num}: luyện tập và mở rộng', lesson_tasks(ids)))
    for title, tokens in EXAM_DAYS:
        learning.append(('exam', title, lesson_tasks([pid(t) for t in tokens.split()])))

    days, block = [], []

    def push(phase, title, tasks):
        minutes = sum(MINUTES[by_id[t['id']]['category']] if t['type'] == 'lesson'
                      else 30 if t['type'] == 'kana' else 30 for t in tasks)
        days.append({'day': len(days) + 1, 'phase': phase, 'title': title, 'minutes': minutes, 'tasks': tasks})

    def review():
        ids = [t['id'] for d in block for t in d['tasks'] if t['type'] == 'lesson']
        kana = [t for d in block for t in d['tasks'] if t['type'] == 'kana']
        span = f"ngày {block[0]['day']}–{block[-1]['day']}"
        push(block[-1]['phase'], f'Ôn tập {span}', [{'type': 'review', 'lessons': ids, 'kana': kana,
                                                     'days': [d['day'] for d in block]}])
        block.clear()

    for i, (phase, title, tasks) in enumerate(learning):
        push(phase, title, tasks)
        block.append(days[-1])
        last_of_phase = i + 1 == len(learning) or learning[i + 1][0] != phase
        if len(block) >= REVIEW_EVERY or (last_of_phase and len(block) >= 3):
            review()

    used = [t['id'] for d in days for t in d['tasks'] if t['type'] == 'lesson']
    assert len(used) == len(set(used)), sorted({i for i in used if used.count(i) > 1})
    missing = set(by_id) - set(used) - LIBRARY_ONLY
    assert not missing, ('bài chưa vào lộ trình', sorted(missing))
    return days
