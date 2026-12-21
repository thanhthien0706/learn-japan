"""Lộ trình N3 theo ngày. Giả định người học đã xong N5 và N4.
Thứ tự: 16 chặng ngữ pháp (103 mẫu, kèm chuyên đề, từ vựng, kanji, đọc, nghe, công việc) → luyện đề JLPT.
Cách xếp ngày dùng chung với plan_n4."""
import plan_n4

TARGET, HARD_CAP, REVIEW_EVERY = plan_n4.TARGET, plan_n4.HARD_CAP, plan_n4.REVIEW_EVERY
VOCAB_CHUNK = 6

PREFIX = {'v': 'tu-vung-n3__', 'g': 'ngu-phap-n3__', 'd': 'doc-hieu__n3__', 'k': 'kanji-n3__', 'j': 'jlpt-n3__',
          'n': 'jlpt-n3__luyen-nghe__', 'w': 'cong-viec-n3__'}

UNITS = {
    1: 'g:uchi-ni-va-aida-ni v:cong-viec k:bai-3-cong-so-to-chuc d:email-thay-doi-lich-hop',
    2: 'g:tabi-ni-va-goto-ni g:ni-tsurete-va-ni-shitagatte v:thoi-gian-trinh-tu k:bai-4-giao-tiep-ngon-ngu d:van-hoa-omotenashi j:cach-lam-phan-nghe-n3 w:hop-neu-y-kien',
    3: 'g:okage-de-va-sei-de g:mono-da-va-mono-desu-kara g:wake-da-va-hazu-da v:suc-khoe-y-te k:bai-9-suc-khoe-y-te d:thong-bao-kham-suc-khoe-cong-ty n:mondai-1-kadai-rikai',
    4: 'g:koto-ni-naru-va-koto-ni-suru g:you-ni-naru-va-you-ni-suru g:you-ni-muc-dich-va-nhac-nho v:nha-o k:bai-10-nha-cua-sinh-hoat d:quy-dinh-su-dung-phong-sinh-hoat w:hop-chot',
    5: 'g:mitai-rashii-youda g:wake-da-wake-dewanai-wake-ga-nai v:cam-xuc-tinh-cach k:bai-5-cam-xuc-tam-ly d:su-khac-biet-giua-nghe-va-noi n:mondai-2-pointo-rikai',
    6: 'g:ba-hodo-va-hodo v:mua-sam-tieu-dung k:bai-12-so-luong-muc-do d:huong-dan-doi-tra-hang-truc-tuyen w:su-co',
    7: 'g:bakari-ka-va-dake-de-naku v:giao-duc k:bai-11-giao-duc-khoa-hoc d:dang-ky-lop-tieng-nhat-thanh-pho',
    8: 'g:to-ittemo-va-toshitemo g:kawari-ni-va-ni-kawatte v:kinh-te k:bai-2-kinh-te-tai-chinh d:email-nho-ho-tro-gui-bao-gia n:mondai-3-gaiyou-rikai w:xin-loi-khach',
    9: 'v:giao-thong-du-lich k:bai-7-dia-ly-do-thi d:thong-bao-sua-chua-bai-do-xe-dap d:thoi-quen-doc-sach-tren-tau',
    10: 'g:ppoi-gachi-gimi g:darake-va-mamire-va-zukume v:tinh-tu-n3 k:bai-8-thien-nhien-khi-hau d:thay-doi-trong-bua-com-gia-dinh w:email',
    11: 'g:furi-wo-suru-va-rashii v:trang-tu-tu-tuong-thanh v:quan-he-con-nguoi k:bai-6-quan-he-con-nguoi d:kinh-nghiem-lam-viec-nhom-o-nhat n:mondai-4-hatsuwa-hyougen',
    12: 'g:koto-wa-nai-va-koto-da g:wake-ni-wa-ikanai v:the-thao-giai-tri k:bai-13-dong-tu-truu-tuong-1 d:can-bang-cong-viec-va-cuoc-song-o-nhat w:kinh-ngu-tiep-khach',
    13: 'g:te-hoshii-va-te-moraitai v:moi-truong k:bai-14-dong-tu-truu-tuong-2 d:van-hoa-mottainai-va-rac-thai-nhua',
    14: 'g:ni-yotte-va-ni-totte g:to-shite-ni-totte-ni-taishite v:xa-hoi-tin-tuc k:bai-1-chinh-tri-phap-luat d:quy-dinh-muon-sach-thu-vien-thanh-pho n:mondai-5-sokuji-outou w:kinh-ngu-nho-va',
    15: 'g:ni-kanshite-ni-tsuite v:cong-nghe v:truyen-thong-quang-cao d:nghe-thuat-lang-nghe-trong-giao-tiep',
    16: 'g:kke-va-tte-van-noi v:dong-tu-ghep k:bai-15-dong-tu-giao-dich-ho-tro d:giao-tiep-khong-loi-trong-cong-ty-nhat w:danh-gia',
}

EXAM_DAYS = [
    ('Cách làm phần chữ và từ vựng, 50 từ nên biết', 'j:cach-lam-phan-chu-tu-vung-n3 50-tu-vung-n3-nen-biet'),
    ('Cách làm phần ngữ pháp, rà 103 mẫu câu', 'j:cach-lam-phan-ngu-phap-n3 g:tong-hop-ngu-phap-n3'),
    ('Cách làm đọc hiểu, đề rút gọn số 1', 'j:cach-lam-phan-doc-hieu-n3 j:de-thi-thu-n3-so-1'),
    ('Đề rút gọn số 2 và 3', 'j:de-thi-thu-n3-so-2 j:de-thi-thu-n3-so-3'),
    ('Đề rút gọn số 4 và 5', 'j:de-thi-thu-n3-so-4 j:de-thi-thu-n3-so-5'),
    ('Thi thử đầy đủ số 1 (140 phút)', 'j:de-thi-thu-n3-day-du-so-1'),
    ('Nghe lại sau đề 1: đề nghe 1, 2', 'n:de-so-1 n:de-so-2'),
    ('Thi thử đầy đủ số 2 (140 phút)', 'j:de-thi-thu-n3-day-du-so-2'),
    ('Nghe lại sau đề 2: đề nghe 3, 4', 'n:de-so-3 n:de-so-4'),
    ('Thi thử đầy đủ số 3: tổng duyệt (140 phút)', 'j:de-thi-thu-n3-day-du-so-3'),
    ('Nghe lại sau đề 3: đề nghe 5, 6', 'n:de-so-5 n:de-so-6'),
]

# Trang tham khảo (kế hoạch khác, nghề nghiệp): chỉ nằm trong thư viện
LIBRARY_ONLY = {'jlpt-n3__thu-thach-60-ngay', 'lo-trinh-on-n3-6-thang-thi-thang-7-2027',
                'viec-lam-tieng-nhat__lo-trinh-n3-n2-xin-viec-cong-ty-nhat', 'viec-lam-tieng-nhat__luong-n3-n2-bao-nhieu',
                'viec-lam-tieng-nhat__n3-lam-duoc-cong-viec-gi'}

MINUTES = {**plan_n4.MINUTES, 'vocab': 25}
LONG = {'ngu-phap-n3__tong-hop-ngu-phap-n3': 45, 'cong-viec-n3__email': 30,
        **{f'ngu-phap-n3__nhom-{n:02d}': 35 for n in range(1, 17)},
        **{f'jlpt-n3__de-thi-thu-n3-day-du-so-{n}': 140 for n in (1, 2, 3)}}


def pid(token):
    if ':' not in token:
        return token
    p, rest = token.split(':', 1)
    return PREFIX[p] + rest


def unit_head(num, by_id):
    gid = f'ngu-phap-n3__nhom-{num:02d}'
    return gid, f'Ngữ pháp chặng {num}', by_id[gid]['title'].split(': ', 1)[1]


def build_plan(lessons):
    import sys
    return plan_n4.build_plan(lessons, sys.modules[__name__])
