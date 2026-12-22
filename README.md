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

Dữ liệu khoá học nằm trong `src/data/n5/`, `n4/`, `n3/`, còn audio, ảnh và PDF nằm trong `public/`. Sửa nội dung thì sửa trực tiếp các file này.

Tài liệu gốc `nihongofree-*/` và các script build đã được xoá; bản cuối còn đủ ở commit `48a8778`:
`git checkout 48a8778 -- nihongofree-n3 nihongofree-n4 nihongofree-n5 scripts package.json`, rồi `npm run data -- n5` (tiếp đến n4, n3).
Build lại sẽ ghi đè mọi chỉnh sửa tay trong `src/data/`.

## Khoá N5 và N4

Từ vựng, kanji, ngữ pháp và lộ trình N5, N4 được dựng từ `src/data/openjlpt/` và phần tiếng Việt trong `scripts/n5/`, `scripts/n4/`:
`units.txt` (dòng thứ n là các từ của bài Minna thứ n trong cấp), `words.tsv`, `kanji.json`, `grammar.tsv`.
Sửa các file đó rồi chạy `python3 scripts/build_course.py n5` (hoặc `n4`); đừng sửa tay các file do script sinh ra.
Sửa câu ví dụ xong thì chạy `python3 scripts/check_n5_examples.py` hoặc `check_n4_examples.py` để dò câu dùng ngữ pháp chưa học tới.

## Khoá N3

N3 không theo số bài Minna nên có script riêng. Phần tiếng Việt nằm trong `scripts/n3/`: `words.tsv` (`từ|chủ đề|nghĩa|ví dụ|dịch`),
`grammar.tsv` (`id|chặng 1–16|nghĩa|cấu trúc|ví dụ|dịch`), `kanji.tsv`, `hanviet.txt`; `plan.goc.json` và `kanji.goc.json`
là bản trước khi thiết kế lại (đừng xoá). Sửa rồi chạy `python3 scripts/build_n3.py`; đổi âm Hán Việt của một từ ở bảng `HANVIET` trong script.
N3 chưa có script dò thứ tự ngữ pháp của câu ví dụ.

## Khoá N2

N2 dựng từ đầu bằng `python3 scripts/build_n2.py` (cần macOS `say` và `ffmpeg`). Trong `scripts/n2/`: `words.tsv`, `grammar.tsv`
(`id|chặng 1–15|nghĩa|cấu trúc|ví dụ|dịch`), `kanji.tsv`, `hanviet.txt` giống N3; bài đọc, nghe, công việc, đề thi và hướng dẫn
viết trong `reading.txt`, `listening.txt`, `work.txt`, `mock.txt`, `guides.txt` (dòng `@` mở bài, `L:/N:/F:/M:` lời thoại,
`Q:` với `+`/`-` đáp án và `E:` giải thích, `T:` đoạn văn, `V:` bản dịch, `P:` mẫu câu, `R:` luyện nói). Audio là giọng máy,
lưu ở `public/n2/audio/` theo mã băm nội dung nên build lại không tạo lại file không đổi. Chữ Hán mới thì thêm nét vào `public/strokes.json`.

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
