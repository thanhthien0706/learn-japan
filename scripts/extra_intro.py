"""Bài nhập môn ở ngày 1: hệ chữ, phát âm và cách học trên web, cho người chưa biết gì."""
from extra_n5 import NOTE, _html

ID = 'nhap-mon-n5__bat-dau'
HTML = f'''<p>{NOTE}</p>
<section><h2>Tiếng Nhật viết bằng gì?</h2>
<p>Một câu tiếng Nhật trộn ba loại chữ. Bạn học lần lượt, không cần biết trước gì cả.</p>
<table><thead><tr><th>Loại chữ</th><th>Dùng để</th><th>Ví dụ</th><th>Học khi nào</th></tr></thead><tbody>
<tr><td>Hiragana</td><td>Trợ từ, đuôi câu, từ thuần Nhật</td><td>ありがとう (arigatou: cảm ơn)</td><td>Ngày 1–6</td></tr>
<tr><td>Katakana</td><td>Từ mượn, tên nước ngoài</td><td>ベトナム (Betonamu: Việt Nam)</td><td>Ngày 7–12</td></tr>
<tr><td>Kanji (chữ Hán)</td><td>Phần mang nghĩa chính của từ</td><td>日本 (nihon: Nhật Bản)</td><td>Từ Minna bài 1</td></tr>
</tbody></table>
<p>Chữ nhỏ nằm trên đầu chữ Hán là <strong>furigana</strong>: cách đọc của chữ đó. Romaji (chữ Latinh) chỉ dùng tạm lúc đầu, hãy bỏ dần sau khi thuộc Hiragana.</p></section>
<section><h2>Phát âm: 5 nguyên âm</h2>
<table><thead><tr><th>Chữ</th><th>Đọc gần giống tiếng Việt</th></tr></thead><tbody>
<tr><td>あ a</td><td>a</td></tr><tr><td>い i</td><td>i</td></tr><tr><td>う u</td><td>ư (không tròn môi)</td></tr>
<tr><td>え e</td><td>ê</td></tr><tr><td>お o</td><td>ô</td></tr></tbody></table>
<ul>
<li>Mỗi chữ kana là <strong>một nhịp</strong> dài bằng nhau. おばさん (cô, bác gái) và おばあさん (bà) khác nhau chỉ vì một nhịp.</li>
<li>Tiếng Nhật không có 6 thanh như tiếng Việt, chỉ lên xuống giọng nhẹ. Đừng thêm dấu sắc, huyền khi đọc.</li>
</ul></section>
<section><h2>Mỗi ngày học thế nào?</h2>
<ol>
<li>Làm từ trên xuống các nhiệm vụ của ngày, xong thì bấm “Đánh dấu hoàn thành”.</li>
<li>Ở bảng chữ cái: bấm vào chữ để nghe, xem “Thứ tự nét”, tự viết lại, rồi làm “Kiểm tra nhanh”.</li>
<li>Phần luyện nói: nghe mẫu, đọc to, ghi âm và nghe lại. Nên dùng tai nghe.</li>
<li>Từ Minna bài 1: mở trang Ôn tập mỗi ngày để gặp lại từ đã học đúng lúc sắp quên.</li>
</ol>
<p>Thời lượng ghi trên web là mức tối thiểu để đi hết nội dung. Người chưa biết gì thường cần thêm nhiều giờ ôn và luyện ngoài con số đó.</p></section>'''


def lesson():
    return {'id': ID, 'title': 'Bắt đầu từ số 0: hệ chữ, phát âm và cách học', 'category': 'guide', 'blocks': [_html(HTML)]}
