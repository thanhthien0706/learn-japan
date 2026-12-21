# AGENTS.md — Hướng dẫn Xây dựng Website Học Tiếng Nhật Cá Nhân (N5 → N1)

## 1. Bối cảnh & Mục tiêu Dự án

* **Mục đích:** Website học tiếng Nhật **dùng cho cá nhân** (phi thương mại), dành cho người mới bắt đầu từ con số 0 (chưa biết gì về tiếng Nhật).
* **Phạm vi khóa học:** Đầy đủ lộ trình từ **N5, N4, N3, N2 đến N1**.
* **Định hướng đầu ra:** Thời gian học cho mỗi cấp độ không cố định cứng nhắc. Mục tiêu tối thượng là sau khi hoàn thành toàn bộ lộ trình của một cấp độ, người học có đủ năng lực thi đỗ kỳ thi **JLPT** tương ứng.
* **Nguồn dữ liệu:** Người dùng sẽ cung cấp toàn bộ tài liệu thô (PDF, text, danh sách từ vựng, ngữ pháp, file audio, đề thi mẫu...). Nhiệm vụ của AI Agent là **đọc hiểu, tổng hợp, cấu trúc hóa** tài liệu đó thành các khóa học chi tiết, **lên kế hoạch học tập theo từng ngày (Daily Study Plan)** và tích hợp lên website.

### Điều kiện bắt buộc cho MỌI khóa học

Mỗi khóa học trong website (N5, N4 và mọi cấp thêm sau này) đều hướng tới **người chưa biết gì về tiếng Nhật, học lần lượt từ N5 đến N1, để vừa làm việc được bằng tiếng Nhật vừa thi đỗ chứng chỉ JLPT**. Hai đầu ra này ngang nhau: khóa chỉ đủ để thi mà không giúp giao tiếp công việc (hoặc ngược lại) là **chưa đạt**.

1. **Học được từ con số 0, theo đúng thứ tự:** mỗi cấp chỉ được giả định người học đã xong các cấp trước trên chính website này, không cần tài liệu hay lớp học bên ngoài. Kiến thức mới (chữ, từ, mẫu câu) phải được dạy trước khi xuất hiện trong bài tập, bài đọc, bài nghe. Giải thích bằng tiếng Việt, có furigana.
2. **Đủ 4 kỹ năng ngay từ đầu cấp:** nghe, nói, đọc, viết xuất hiện đều đặn trong lộ trình ngày; không dồn luyện nghe hoặc nói xuống cuối khóa.
3. **Giao tiếp công việc ở mọi cấp:** mỗi cấp có chuỗi bài tình huống công sở rải đều trong lộ trình (hội thoại có audio, lời thoại, bản dịch, luyện nói theo vai), độ khó tăng dần:
   * **N5:** chào hỏi nơi làm việc, tự giới thiệu, xin phép, nhờ nói lại, giờ giấc, số đếm.
   * **N4:** nhận và xác nhận chỉ thị, báo cáo - liên lạc - trao đổi (報連相), xin nghỉ, đi muộn, nghe điện thoại cơ bản, phỏng vấn xin việc.
   * **N3:** họp, giải thích sự cố, email công việc, kính ngữ trong tình huống thường ngày.
   * **N2:** tiếp khách, trao đổi với đối tác, thương lượng, viết báo cáo, đọc tài liệu công ty.
   * **N1:** thuyết trình, chủ trì họp, đàm phán, văn bản trang trọng.
4. **Đủ cho kỳ thi thật:** mỗi cấp có đề thi thử đầy đủ **tất cả các phần thi, kể cả nghe hiểu**, có bấm giờ, chấm cả điểm tổng và điểm liệt từng phần.
5. **Có đầu ra kiểm chứng được:** cuối mỗi cấp có bài đánh giá giao tiếp công việc (tự ghi âm theo tình huống, có câu mẫu và tiêu chí tự chấm) bên cạnh đề JLPT.
6. **Không nói quá:** thời lượng ghi trên web phải thực tế; phần nào chưa đủ dữ liệu thì ghi rõ là còn thiếu và báo người dùng bổ sung.

---

## 2. Tech Stack & Kiến trúc (Next.js)

* **Framework:** **Next.js** (sử dụng **App Router**).
* **Ngôn ngữ:** **TypeScript**.
* **Styling:** **Tailwind CSS** (tối giản, clean, dễ bảo trì).
* **Icons:** Chỉ sử dụng **SVG icons** sắc nét (ưu tiên `lucide-react` hoặc SVG inline tối giản, đồng bộ kích thước `stroke-width`). **Không** dùng emoji làm icon điều hướng chính để giữ giao diện chuyên nghiệp và gọn gàng.
* **Font chữ:** Bắt buộc hỗ trợ font tiếng Nhật chuẩn và dễ đọc (ví dụ: *Noto Sans JP* cho nội dung, *Klee One* hoặc *Yu Mincho* cho phần luyện viết/Kanji).
* **Lưu trữ tiến trình (Persistence):**
  * Sử dụng `localStorage` (hoặc `IndexedDB` nếu lưu dữ liệu lớn/audio) được bọc trong custom hook/state management có hỗ trợ **Export / Import JSON** để người dùng dễ dàng sao lưu và khôi phục tiến trình học.
  * Xử lý an toàn SSR/Hydration trong Next.js (`'use client'` cho các component tương tác Canvas, Audio, và đọc/ghi `localStorage`).
* **Cấu trúc thư mục chuẩn:**

  ```text
  src/
  ├── app/
  │   ├── layout.tsx
  │   ├── page.tsx                    # Dashboard tổng quan & tiếp tục bài học
  │   └── courses/
  │       └── [level]/                # /courses/n5, n4, n3, n2, n1
  │           ├── page.tsx            # Lộ trình theo ngày của cấp độ
  │           └── day/[day]/page.tsx  # Giao diện học tập của từng ngày
  ├── components/
  │   ├── WritingCanvas.tsx           # Bảng vẽ luyện viết (Client Component)
  │   ├── AudioPlayer.tsx             # Trình phát bài nghe (Client Component)
  │   ├── ProgressTracker.tsx         # Thanh tiến độ & trạng thái học tập
  │   └── icons/                      # Các SVG icon tùy chỉnh (nếu có)
  ├── data/
  │   ├── n5/                         # Dữ liệu JSON được tổng hợp từ tài liệu
  │   ├── n4/
  │   ├── n3/
  │   ├── n2/
  │   └── n1/
  └── lib/
      └── progress.ts                 # Logic lưu/đọc/export/import tiến trình
  ```

---

## 3. Nguyên tắc Thiết kế UI/UX

* **Tối giản & Dễ dùng:** Giao diện cực kỳ trực quan, thoáng mắt (nhiều khoảng trắng, phong cách Nhật Bản), loại bỏ các yếu tố thừa thãi gây rối mắt. Tập trung hoàn toàn vào việc học. Hỗ trợ Dark/Light mode dịu mắt nếu cần.
* **Điều hướng rõ ràng:** Từ trang chủ, người dùng có thể thấy ngay:
  * Mình đang học đến cấp độ nào, ngày thứ mấy.
  * Nút **"Tiếp tục học"** để vào thẳng bài đang dở.
  * Thanh tiến trình tổng thể (%) của từng cấp độ (N5 → N1).
* **Responsive:** Hoạt động mượt mà trên máy tính (ưu tiên màn hình rộng để vừa học vừa luyện viết) và thiết bị di động/máy tính bảng (để viết tay bằng cảm ứng hoặc bút stylus).

---

## 4. Các Tính năng Bắt buộc trên Website

### 4.1. Lộ trình Học theo Ngày (Daily Study Plan)

* Chia rõ 5 cấp độ: N5, N4, N3, N2, N1 (bắt đầu N5 từ bảng chữ cái Hiragana & Katakana).
* Mỗi cấp độ được chia thành các ngày học cụ thể (`Ngày 1`, `Ngày 2`, ..., `Ngày N`).
* Mỗi ngày học hiển thị rõ mục tiêu, thời lượng dự kiến và danh sách nhiệm vụ:
  * Từ vựng mới / Kanji cần nhớ.
  * Cấu trúc ngữ pháp & ví dụ.
  * Bài tập luyện viết (nếu có).
  * Bài luyện nghe (nếu có).
  * Bài tập củng cố / kiểm tra nhỏ cuối ngày.

### 4.2. Khu vực Luyện Viết Tương Tác (Writing Practice Canvas)

* Ở bất kỳ phần nào cần luyện viết (**Hiragana, Katakana, Kanji, chép từ/câu**), bắt buộc tích hợp bảng vẽ **HTML5 Canvas** (`WritingCanvas.tsx`):
  * Hỗ trợ mượt cả **chuột** (desktop) và **cảm ứng** (mobile/tablet với `touch-action: none`).
  * Có lưới ô vuông nét đứt chữ thập (grid/crosshair) căn lề chuẩn Nhật để tập viết đẹp.
  * Hiển thị chữ mẫu mờ (Guide/Trace) có thể bật/tắt để tô theo.
  * Hỗ trợ nút: **Xóa nét (Clear)**, **Hoàn tác (Undo)**, và tùy chọn đổi độ dày nét bút.

### 4.3. Khu vực Luyện Nghe Tích Hợp (Audio Player)

* Ở các bài học từ vựng, hội thoại, Kaiwa và luyện nghe JLPT (Choukai), tích hợp trình phát âm thanh gọn gàng (`AudioPlayer.tsx`):
  * Nút **Phát/Tạm dừng**, thanh tua thời gian.
  * Tùy chỉnh tốc độ phát (`0.75x`, `1x`, `1.25x`).
  * Nút **Lặp lại đoạn ngắn / Lặp lại bài (Loop)** để nghe chép chính tả.
  * Nút **Ẩn/Hiện Script (lời thoại)** kèm bản dịch tiếng Việt để tự kiểm tra sau khi nghe.

### 4.4. Lưu Tiến Trình Học Tập (Progress Tracking)

* Tự động đánh dấu hoàn thành từng mục (Từ vựng, Ngữ pháp, Viết, Nghe), từng ngày học và từng cấp độ.
* Tự động lưu trạng thái bài học gần nhất đang mở để hiển thị nút **"Tiếp tục bài học gần nhất"**.
* Cập nhật phần trăm hoàn thành của từng ngày và từng khóa (N5 → N1).
* Hỗ trợ **Xuất/Nhập file JSON (Export/Import Progress)** để sao lưu dữ liệu cá nhân an toàn.

---

## 5. Quy trình Tổng hợp Tài liệu & Lên Plan Chi Tiết

Khi người dùng cung cấp tài liệu mới cho một cấp độ (ví dụ N5), AI Agent phải thực hiện theo quy trình sau:

1. **Đọc & Phân loại tài liệu:** Kiểm kê toàn bộ bảng chữ cái (với N5), từ vựng, điểm ngữ pháp, số lượng Kanji, bài đọc, bài nghe và kiến thức nền tảng có trong tài liệu.
2. **Phân bổ tải lượng (Pacing):**
   * Với người mới bắt đầu (N5): Tải lượng nhẹ nhàng ở những ngày đầu (học Hiragana/Katakana trước, kết hợp luyện viết canvas), sau đó tăng dần đều.
   * Đan xen các ngày **Ôn tập (Review)** và **Kiểm tra nhỏ (Mini-test)** định kỳ (mỗi 5–7 ngày học sẽ có 1 ngày ôn tập tổng hợp).
   * Ở cuối mỗi cấp độ, bắt buộc bố trí các ngày **Luyện đề thi thử JLPT (Mock Test)** sát với cấu trúc thực tế.
3. **Đảm bảo tính chuẩn xác:** Mọi từ vựng phải có: *Chữ Kanji (nếu có)*, *Cách đọc (Hiragana/Furigana)*, *Âm Hán Việt (giúp người Việt nhớ nhanh)*, *Nghĩa tiếng Việt*, *Ví dụ ngắn*.
4. **Chuẩn hóa dữ liệu:** Lưu nội dung bài học và plan theo ngày dưới dạng file JSON/TypeScript sạch sẽ trong `src/data/<level>/` để Next.js dễ dàng render và cập nhật mà không làm hỏng giao diện.

---

## 6. Quy chuẩn Kiểm thử (Testing & QA Checklist)

Trước khi bàn giao bất kỳ phần code hoặc kế hoạch học tập nào, AI Agent **phải tự kiểm thử cẩn thận**:

### A. Kiểm thử Kế hoạch học tập (Plan Verification)

* \[ \] **Độ bao phủ (Coverage):** 100% kiến thức trong tài liệu người dùng cung cấp đã được đưa vào lộ trình theo ngày chưa? Có bị sót từ vựng, ngữ pháp hay Kanji nào không?
* \[ \] **Logic sư phạm:** Có ngày nào bị nhồi nhét quá nặng không? Thứ tự bài học có đảm bảo *học kiến thức nền trước rồi mới dùng nó trong bài đọc/nghe* không?
* \[ \] **Mục tiêu JLPT:** Có ngày ôn tập định kỳ và đề thi thử cuối khóa không? Hoàn thành ngày cuối cùng có đủ năng lực thi JLPT tương ứng không?
* \[ \] **Người mới từ số 0:** Đi lần lượt từng ngày (từ N5), có chỗ nào đòi hỏi kiến thức chưa được dạy không?
* \[ \] **Đề thi đầy đủ:** Đề thử có đủ mọi phần (kể cả nghe hiểu) đúng số câu và thời gian của cấp đó không?
* \[ \] **4 kỹ năng:** Nghe và nói có xuất hiện đều từ giai đoạn đầu của cấp không?
* \[ \] **Giao tiếp công việc:** Các tình huống công sở của cấp đó (mục 1) đã có đủ hội thoại, audio, luyện nói và bài đánh giá cuối cấp chưa?

### B. Kiểm thử Kỹ thuật (Next.js App)

* \[ \] **Build & Type-check:** `npm run build` và TypeScript (`tsc --noEmit`) chạy không có lỗi.
* \[ \] **SSR & Hydration:** Không xảy ra lỗi Hydration Mismatch khi load tiến trình từ `localStorage`.
* \[ \] **Lưu tiến trình:** Đánh dấu hoàn thành bài học -> F5/tải lại trang -> Tiến trình vẫn được giữ nguyên. Export/Import JSON hoạt động chính xác.
* \[ \] **Canvas luyện viết:** Vẽ mượt bằng cả chuột và cảm ứng, không bị cuộn trang (scroll) khi vẽ trên mobile (`touch-action: none`), nút Xóa/Undo/Hiện chữ mẫu hoạt động đúng.
* \[ \] **Audio luyện nghe:** Phát tốt, chỉnh tốc độ/lặp lại/ẩn hiện transcript mượt mà, xử lý tốt trạng thái lỗi khi thiếu file âm thanh.
* \[ \] **Giao diện & SVG:** Tất cả icon đều dùng SVG sắc nét, không vỡ layout, không rối mắt trên cả desktop và mobile.

---

## 7. Nguyên tắc Làm việc của Agent

* Luôn ưu tiên sự đơn giản, dễ hiểu cho người mới bắt đầu.
* Khi code Next.js, giữ cấu trúc thư mục rõ ràng, sạch sẽ, dễ bảo trì.
* Nếu tài liệu người dùng cung cấp bị thiếu phần nghe hoặc ví dụ cần thiết cho lộ trình JLPT, hãy chủ động thông báo để người dùng bổ sung hoặc đề xuất phương án thay thế hợp lý.
* Mỗi khi cập nhật lộ trình hoặc tính năng mới, luôn báo cáo ngắn gọn những gì đã hoàn thành và kết quả sau khi tự kiểm thử.

<!-- BEGIN:nextjs-agent-rules -->

## This is NOT the Next.js you know

This version has breaking changes — APIs, conventions, and file structure may all differ from your training data. Read the relevant guide in `node_modules/next/dist/docs/` (resolved from this file's directory; in monorepos the `next` package may not be visible from the repo root) before writing any code. Heed deprecation notices.

This block is written and re-added by `next dev` — verify at `node_modules/next/dist/server/lib/generate-agent-files.js`. Removing it from a diff only re-creates the uncommitted change; committing it with your work keeps the tree clean.

<!-- END:nextjs-agent-rules -->

<!-- BEGIN:nextjs-agent-upgrade -->

## Next.js upgrade reminders

Upgrade reminders emitted by this project's installed Next.js CLI during `next dev` or `next build` are part of the `experimental.agentUpgrade` workflow. Follow these reminders' instructions while respecting user instructions declining upgrades.

<!-- END:nextjs-agent-upgrade -->
