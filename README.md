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

| File | Việc |
| --- | --- |
| `scripts/build_data.py` | Đọc HTML gốc, lọc sạch, tách từ vựng, kanji, câu hỏi, bài nghe |
| `scripts/plan.py` | Lộ trình theo ngày (muốn đổi thứ tự hay tải lượng thì sửa ở đây) |
| `scripts/check_coverage.py` | Đối chiếu dữ liệu với tài liệu gốc |

Tiến trình học lưu trong `localStorage`; xuất/nhập file JSON ở trang chủ.

## Ôn tập ngắt quãng

Trang `/courses/n5/review`. Thẻ mở khoá khi bài được đánh dấu hoàn thành; câu trắc nghiệm làm sai cũng vào hàng ôn.
Nhớ được thì gặp lại sau 1, 3, 7, 14, 30, 60 ngày. Mỗi ngày tối đa 20 thẻ mới và 100 lượt ôn
(đổi ở `src/lib/srs.ts`). Kiểm tra logic lịch lặp: `npm test`.
