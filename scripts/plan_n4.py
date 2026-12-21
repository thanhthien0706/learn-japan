"""Lộ trình N4 theo ngày. Giả định người học đã xong N5 (không có chặng kana).
Thứ tự: 25 bài Minna 26–50 (kèm chuyên đề ngữ pháp, từ vựng, kanji, đọc hiểu, nghe) → luyện đề JLPT.
Mỗi bài Minna được xếp thành 1–2 ngày, tải cân bằng, tối đa HARD_CAP phút/ngày."""
import math
import sys

unit_head = None  # gán ở cuối file
VOCAB_CHUNK = 8
REVIEW_EVERY = 6   # sau 6 ngày học có 1 ngày ôn tập
TARGET = 60        # số phút mục tiêu cho một ngày
HARD_CAP = 65      # không ngày học nào vượt quá mức này

PREFIX = {'v': 'tu-vung-n4__', 'g': 'ngu-phap-n4__', 'd': 'doc-hieu__n4__', 'k': 'kanji-n4__', 'j': 'jlpt-n4__',
          'n': 'jlpt-n4__luyen-nghe__', 'w': 'cong-viec-n4__'}

# bài Minna -> các nhóm bài đi kèm theo đúng thứ tự học: g ngữ pháp, v từ vựng, k kanji, d đọc hiểu, n/j nghe và hướng dẫn
UNITS = {
    26: 'g:kara-va-node-khac-nhau v:dien-thoai-tin-nhan v:dong-tu-n4-phan-1 k:bai-1-thoi-gian-mua',
    27: 'g:the-kha-nang g:dake-va-shika v:dong-tu-n4-phan-2',
    28: 'g:nagara-va-shi v:so-thich-van-hoa k:bai-2-gia-dinh d:email-nho-doi-ca',
    29: 'g:tu-dong-tu-va-tha-dong-tu g:te-iru-va-te-aru v:cap-tu-dong-tu-tha-dong-tu d:thong-bao-kiem-tra-dien',
    30: 'g:te-shimau-te-oku-te-miru v:nha-cua-sinh-hoat k:bai-3-mau-sac-thien-nhien d:tin-nhan-hen-di-xem-phim w:chi-thi',
    31: 'g:the-y-chi v:du-lich-khach-san k:bo-sung-1 d:ghi-chu-ban-giao-cong-viec w:bao-cao',
    32: 'g:kamoshirenai-va-deshou v:suc-khoe-benh-vien k:bai-4-an-uong d:lan-dau-di-suoi-nuoc-nong j:cach-lam-phan-nghe-n4 n:mondai-1-kadai-rikai',
    33: 'g:the-menh-lenh-va-cam-chi v:giao-thong d:thoi-quen-doc-sach-tren-tau',
    34: 'g:bang-chia-dong-tu-n4 v:cong-viec-van-phong k:bai-5-noi-chon d:chuyen-nha-va-phan-loai-rac',
    35: 'g:cau-dieu-kien-to-ba-tara-nara v:thoi-tiet-thien-tai d:thong-bao-kham-suc-khoe n:mondai-2-pointo-rikai w:trao-doi',
    36: 'v:tinh-cach-cam-xuc k:bai-6-hoc-tap d:huong-dan-dat-phong-ryokan',
    37: 'g:the-bi-dong v:quan-he-xa-hoi k:bo-sung-2 d:poster-le-hoi-giao-luu-quoc-te',
    38: 'v:may-tinh-internet k:bai-7-chu-viet-ngon-ngu d:lich-truc-nhat-ky-tuc-xa n:mondai-3-hatsuwa-hyougen',
    39: 'v:mua-sam-dich-vu d:tin-nhan-huy-hen-va-xin-loi w:di-muon',
    40: 'g:ka-dou-ka-cau-hoi-long v:am-thuc-nau-an k:bai-8-cong-viec d:bai-ke-lan-dau-di-lam-them',
    41: 'g:cho-nhan-ageru-kureru-morau v:buu-dien-ngan-hang k:bai-9-di-chuyen d:thu-cam-on-gia-dinh-homestay n:mondai-4-sokuji-outou',
    42: 'g:tame-ni-va-you-ni v:hoc-tap-thi-cu d:thong-bao-doi-gio-xe-buyt',
    43: 'g:sou-desu-va-you-desu v:tinh-tu-trang-tu-n4 k:bai-10-dong-tu-1 d:thong-bao-tiem-chung-benh-vien',
    44: 'g:yasui-nikui-sugiru v:the-thao k:bo-sung-3 d:bang-gia-lop-hoc-the-thao',
    45: 'g:noni-va-node v:le-hoi-su-kien k:bai-11-dong-tu-2 d:noi-quy-phong-tap-the-hinh',
    46: 'g:tokoro-va-bakari v:su-co-khan-cap d:buc-thu-gui-ban-be',
    47: 'g:to-itte-imashita-truyen-loi v:kinh-te-xa-hoi k:bai-12-tinh-chat',
    48: 'g:the-sai-khien k:bai-13-co-the-suc-khoe w:xin-nghi',
    49: 'g:kinh-ngu-co-ban v:kinh-ngu-giao-tiep k:bai-14-doi-song w:dien-thoai',
    50: 'g:bai-tap-chia-the-n4 n:de-so-1 w:phong-van w:danh-gia',
}

EXAM_DAYS = [
    ('Cách làm phần chữ và từ vựng, tra 150 kanji', 'j:cach-lam-phan-chu-tu-vung-n4 k:150-kanji-n4'),
    ('Cách làm phần ngữ pháp, rà 86 mẫu câu', 'j:cach-lam-phan-ngu-phap-n4 g:tong-hop-ngu-phap-n4'),
    ('Cách làm đọc hiểu và chia thời gian', 'j:cach-lam-phan-doc-hieu-n4 chien-thuat-phan-bo-thoi-gian-thi-jlpt-n5-n1-bang-dem-phut-chi-tiet'),
    ('Đề rút gọn số 1 và 2', 'j:de-thi-thu-n4-so-1 j:de-thi-thu-n4-so-2'),
    ('Đề rút gọn số 3 và 4', 'j:de-thi-thu-n4-so-3 j:de-thi-thu-n4-so-4'),
    ('Đề rút gọn số 5', 'j:de-thi-thu-n4-so-5'),
    ('Thi thử đầy đủ số 1 (115 phút)', 'j:de-thi-thu-n4-day-du-so-1'),
    ('Nghe lại sau đề 1: đề nghe 2, 3, 4', 'n:de-so-2 n:de-so-3 n:de-so-4'),
    ('Thi thử đầy đủ số 2 (115 phút)', 'j:de-thi-thu-n4-day-du-so-2'),
    ('Nghe lại sau đề 2: đề nghe 5, 6, 7', 'n:de-so-5 n:de-so-6 n:de-so-7'),
    ('Thi thử đầy đủ số 3: tổng duyệt (115 phút)', 'j:de-thi-thu-n4-day-du-so-3'),
    ('Nghe lại sau đề 3: đề nghe 8, 9', 'n:de-so-8 n:de-so-9'),
]

# Trang tham khảo (kế hoạch khác, giới thiệu sách, nghề nghiệp): chỉ nằm trong thư viện
LIBRARY_ONLY = {'jlpt-n4__thu-thach-60-ngay', 'lo-trinh-on-n4-6-thang-thi-thang-7-2027', 'lo-trinh-mua-sach-tiet-kiem-n5-den-n4',
                'sach-kanji-n5-n4-de-tu-hoc', 'viec-lam-tieng-nhat__n4-lam-duoc-cong-viec-gi'}

MINUTES = {'vocab': 20, 'grammar': 20, 'kanji': 30, 'reading': 10, 'listening': 20, 'mock': 25, 'guide': 10, 'work': 20}
# Trang rất dài: tính thời gian riêng
LONG = {'ngu-phap-n4__tong-hop-ngu-phap-n4': 40,
        **{f'jlpt-n4__de-thi-thu-n4-day-du-so-{n}': 115 for n in (1, 2, 3)}}


def pid(token):
    if ':' not in token:
        return token
    p, rest = token.split(':', 1)
    return PREFIX[p] + rest


def shorten(s, n=64):
    if len(s) <= n:
        return s
    cut = s[:n].rsplit(', ', 1)[0]
    return cut + '…'


def minna_head(num, by_id):
    mid = f'ngu-phap-minna-no-nihongo-bai-{num}'
    return mid, f"Minna bài {num}", shorten(by_id[mid]['title'].split(': ', 1)[1])


def build_plan(lessons, cfg=None):
    """cfg: module lộ trình của cấp khác dùng chung cách xếp ngày; bỏ trống là N4."""
    cfg = cfg or sys.modules[__name__]
    by_id = {l['id']: l for l in lessons}

    def minutes(i):
        lesson = by_id[i]
        drill = 5 if lesson['category'] == 'grammar' and any(b['t'] == 'listen' for b in lesson['blocks']) else 0
        return cfg.LONG.get(i) or cfg.MINUTES[lesson['category']] + drill

    def pack(ids):
        """Chia dãy bài (giữ thứ tự) thành ít ngày nhất có thể, tải đều nhau."""
        total = sum(minutes(i) for i in ids)
        n = max(1, math.ceil(total / TARGET))
        goal, out, cur, cur_min = total / n, [], [], 0
        for i in ids:
            m = minutes(i)
            if cur and (cur_min + m > HARD_CAP or (cur_min >= goal - 5 and len(out) < n - 1)):
                out.append(cur); cur, cur_min = [], 0
            cur.append(i); cur_min += m
        out.append(cur)
        return out

    learning = []  # (phase, title, ids[, tùy chọn của ngày kiểm tra tổng hợp])
    for num, spec in cfg.UNITS.items():
        mid, head, name = cfg.unit_head(num, by_id)
        groups = pack([mid] + [cfg.pid(t) for t in spec.split()])
        for k, ids in enumerate(groups):
            title = f'{head}: {name}' if k == 0 else f'{head}: luyện tập và mở rộng' + (f' ({k + 1})' if k > 1 else '')
            learning.append(('core', title, ids))
    # Ngày kiểm tra tổng hợp kanji và từ vựng, theo đúng thứ tự đã học
    order = [cfg.pid(t) for spec in cfg.UNITS.values() for t in spec.split()]
    kanji = [i for i in order if i.startswith(cfg.PREFIX['k'])]
    vocab = [i for i in order if i.startswith(cfg.PREFIX['v'])]
    chunks = lambda xs, n: [xs[i:i + n] for i in range(0, len(xs), n)]
    for part, ids in enumerate(chunks(kanji, math.ceil(len(kanji) / 2)), 1):
        learning.append(('exam', f'Ôn kanji ({part}/2): {len(ids)} bài', ids, {'title': f'Kiểm tra kanji phần {part}/2', 'words': 24}))
    for part, ids in enumerate(chunks(vocab, cfg.VOCAB_CHUNK), 1):
        learning.append(('exam', f'Ôn từ vựng ({part}/3): {len(ids)} chủ đề', ids, {'title': f'Kiểm tra từ vựng phần {part}/3', 'words': 60}))
    for title, tokens in cfg.EXAM_DAYS:
        learning.append(('exam', title, [cfg.pid(t) for t in tokens.split()]))

    days, block = [], []

    def push(phase, title, tasks):
        mins = sum(minutes(t['id']) if t['type'] == 'lesson' else 40 if t.get('words') == 60 else 30 for t in tasks)
        days.append({'day': len(days) + 1, 'phase': phase, 'title': title, 'minutes': mins, 'tasks': tasks})

    def review():
        ids = [t['id'] for d in block for t in d['tasks'] if t['type'] == 'lesson']
        push(block[-1]['phase'], f"Ôn tập ngày {block[0]['day']}–{block[-1]['day']}",
             [{'type': 'review', 'lessons': ids, 'kana': [], 'days': [d['day'] for d in block]}])
        block.clear()

    for i, (phase, title, ids, *extra) in enumerate(learning):
        if extra:  # ngày kiểm tra tổng hợp: tự là một bài ôn tập, không tính vào nhịp ôn 6 ngày
            push(phase, title, [{'type': 'review', 'lessons': ids, 'kana': [], 'days': [len(days) + 1], **extra[0]}])
            continue
        push(phase, title, [{'type': 'lesson', 'id': x} for x in ids])
        block.append(days[-1])
        last_of_phase = i + 1 == len(learning) or learning[i + 1][0] != phase
        if len(block) >= REVIEW_EVERY or (last_of_phase and len(block) >= 3):
            review()

    used = [t['id'] for d in days for t in d['tasks'] if t['type'] == 'lesson']
    assert len(used) == len(set(used)), sorted({i for i in used if used.count(i) > 1})
    missing = set(by_id) - set(used) - cfg.LIBRARY_ONLY
    assert not missing, ('bài chưa vào lộ trình', sorted(missing))
    unknown = set(used) - set(by_id)
    assert not unknown, ('bài không tồn tại', sorted(unknown))
    over = [d['day'] for d in days if d['phase'] and d['tasks'][0]['type'] == 'lesson' and d['minutes'] > HARD_CAP
            and not any('day-du' in t['id'] for t in d['tasks'])]  # đề đầy đủ phải làm liền một buổi
    assert not over, ('ngày quá tải', over)
    return days


unit_head = minna_head
