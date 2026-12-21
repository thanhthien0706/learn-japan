# Học tiếng Nhật cá nhân (N5 → N1)

## Chạy web

```bash
npm install
npm run dev        # http://localhost:3000
```

Bản chạy ổn định: `npm run build && npm start`.

**Mở trên điện thoại (cùng Wi-Fi):** dùng `npm run build && npm start`, rồi vào `http://<IP-máy-tính>:3000`.
Đừng dùng `npm run dev` cho việc này: Next chặn địa chỉ khác `localhost`, trang hiện ra nhưng không bấm được.
Mỗi địa chỉ lưu tiến trình riêng, muốn chuyển thì xuất/nhập file JSON.

## Dữ liệu

`nihongofree-n5/` là tài liệu gốc, không sửa trực tiếp. `npm run data` chuyển tài liệu thành
`src/data/n5/` và chép audio, ảnh, PDF sang `public/n5/`.
N4 và N3 làm tương tự: `npm run data -- n4`, `npm run data -- n3` (N3 cần dữ liệu N5 và N4 đã tạo trước).

| File | Việc |
| --- | --- |
| `scripts/build_data.py` | Đọc HTML gốc, lọc sạch, tách từ vựng, kanji, câu hỏi, bài nghe |
| `scripts/extra_n5.py`, `extra_n5_minna.py`, `extra_n5_mock.py` | Nội dung N5 soạn bổ sung: bài tập Minna, 3 đề đầy đủ, từ còn thiếu |
| `scripts/extra_n5_them.py` | Từ và ngữ pháp N5 còn thiếu khi đối chiếu với OpenJLPT |
| `scripts/only_openjlpt.py` | Loại từ vựng và kanji không có trong OpenJLPT |
| `scripts/extra_listen.py` | Luyện nghe cuối mỗi bài Minna; audio giọng máy, tạo file mới cần macOS (`say`) |
| `scripts/extra_work*.py` | Bài công việc: mẫu câu, hội thoại, đóng vai, đánh giá cuối cấp (audio cần `say` và `ffmpeg`) |
| `scripts/extra_intro.py`, `extra_furigana.py` | Bài nhập môn ngày 1; furigana cho chữ chưa dạy trong đề thi |
| `scripts/extra_n3_mock.py`, `extra_work_n3.py` | N3 do trợ lý soạn: 3 đề đầy đủ, 9 câu 即時応答, bài công việc và đánh giá |
| `scripts/plan_n3.py`, `plan_n4.py` | Lộ trình N3, N4 |
| `scripts/plan.py` | Lộ trình theo ngày (muốn đổi thứ tự hay tải lượng thì sửa ở đây) |
| `scripts/check_coverage.py` | Đối chiếu dữ liệu với tài liệu gốc |

Tiến trình học lưu trong `localStorage`; xuất/nhập file JSON ở trang chủ.

## Tra cứu N5–N1

`src/data/openjlpt/` là bản sao dữ liệu của [OpenJLPT](https://github.com/evanclan/OpenJLPT) (commit `0d1d341`, CC BY-SA 4.0),
không sửa trực tiếp. Trang `/courses/<cấp>/ref/vocab`, `kanji`, `grammar` đọc từ đây; nghĩa tiếng Việt và âm Hán Việt
được ghép từ dữ liệu khoá học khi trùng từ hoặc chữ.

## Thứ tự nét

Nút “Thứ tự nét” trên bảng viết đọc `public/strokes.json`, trích từ [KanjiVG](https://kanjivg.tagaini.net)
(© Ulrich Apel, CC BY-SA 3.0). Thêm bài có chữ Hán mới thì chạy lại `scripts/build_strokes.py`.

## Ôn tập ngắt quãng

Trang `/courses/n5/review`. Thẻ mở khoá khi bài được đánh dấu hoàn thành; câu trắc nghiệm làm sai cũng vào hàng ôn.
Nhớ được thì gặp lại sau 1, 3, 7, 14, 30, 60 ngày. Mỗi ngày tối đa 20 thẻ mới và 100 lượt ôn
(đổi ở `src/lib/srs.ts`). Kiểm tra logic lịch lặp: `npm test`.
