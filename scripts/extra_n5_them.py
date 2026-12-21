"""N5: từ và ngữ pháp còn thiếu khi đối chiếu với OpenJLPT (docs/con-thieu-N5-N3.md), gắn vào bài Minna."""
from extra_n5 import NOTE, _html, _quizzes
from extra_kanji_n4 import reading, ruby, surface

# (bài Minna, từ[cách đọc], âm Hán Việt, nghĩa, ví dụ, dịch)
WORDS = [
    (1, 'はい', '', 'vâng, dạ', 'はい、そうです。', 'Vâng, đúng vậy.'),
    (1, 'ええ', '', 'vâng, ừ (nhẹ nhàng hơn はい)', 'ええ、そうです。', 'Ừ, đúng rồi.'),
    (1, '生徒[せいと]', 'SINH ĐỒ', 'học sinh', '私[わたし]は 生徒[せいと]じゃありません。', 'Tôi không phải học sinh.'),
    (2, '字引[じびき]', 'TỰ DẪN', 'từ điển (cách nói cũ của じしょ)', 'これは 字引[じびき]です。', 'Đây là từ điển.'),
    (2, 'ラジオ', '', 'radio, đài', 'それは 私[わたし]の ラジオです。', 'Đó là đài radio của tôi.'),
    (2, 'テープ', '', 'băng (cát-xét), băng dính', 'これは 何[なん]の テープですか。', 'Đây là băng gì?'),
    (2, 'ハンカチ', '', 'khăn tay', 'その ハンカチは だれのですか。', 'Khăn tay đó của ai?'),
    (3, '辺[へん]', 'BIÊN', 'vùng, khu quanh đây', 'すみません、銀行[ぎんこう]は どの 辺[へん]ですか。', 'Xin lỗi, ngân hàng ở khoảng nào?'),
    (3, 'こっち', '', 'phía này (nói thân mật của こちら)', '食堂[しょくどう]は こっちです。', 'Nhà ăn ở phía này.'),
    (3, 'そっち', '', 'phía đó (nói thân mật của そちら)', 'トイレは そっちですか。', 'Nhà vệ sinh ở phía đó à?'),
    (3, '廊下[ろうか]', 'LANG HẠ', 'hành lang', '電話[でんわ]は 廊下[ろうか]です。', 'Điện thoại ở hành lang.'),
    (3, 'ワイシャツ', '', 'áo sơ mi', 'この ワイシャツは いくらですか。', 'Áo sơ mi này bao nhiêu tiền?'),
    (3, '背広[せびろ]', 'BỐI QUẢNG', 'bộ com-lê nam', 'その 背広[せびろ]は いくらですか。', 'Bộ com-lê đó bao nhiêu tiền?'),
    (4, '零[れい]', 'LINH', 'số không', '零時[れいじ]に 寝[ね]ます。', 'Tôi ngủ lúc 0 giờ.'),
    (4, 'ゼロ', '', 'số không', '電話番号[でんわばんごう]は ゼロ三[さん]です。', 'Số điện thoại bắt đầu bằng 03.'),
    (4, '一昨年[おととし]', 'NHẤT TẠC NIÊN', 'năm kia', '一昨年[おととし] 日本語[にほんご]を 勉強[べんきょう]しました。', 'Năm kia tôi đã học tiếng Nhật.'),
    (5, '再来年[さらいねん]', 'TÁI LAI NIÊN', 'năm sau nữa', '再来年[さらいねん] 日本[にほん]へ 行[い]きます。', 'Năm sau nữa tôi đi Nhật.'),
    (6, '夕飯[ゆうはん]', 'TỊCH PHẠN', 'cơm tối', 'うちで 夕飯[ゆうはん]を 食[た]べます。', 'Tôi ăn cơm tối ở nhà.'),
    (6, 'バター', '', 'bơ', 'パンと バターを 買[か]います。', 'Tôi mua bánh mì và bơ.'),
    (6, 'レコード', '', 'đĩa hát', '日曜日[にちようび]、レコードを 聞[き]きます。', 'Chủ nhật tôi nghe đĩa hát.'),
    (6, 'ニュース', '', 'tin tức', '毎朝[まいあさ] ニュースを 見[み]ます。', 'Sáng nào tôi cũng xem tin tức.'),
    (7, 'ナイフ', '', 'dao (dao ăn, dao nhỏ)', 'ナイフで パンを 切[き]ります。', 'Cắt bánh mì bằng dao.'),
    (7, 'ちゃわん', '', 'bát ăn cơm', '母[はは]に ちゃわんを あげました。', 'Tôi đã tặng mẹ cái bát.'),
    (7, 'ラジカセ', '', 'đài cát-xét', '父[ちち]に ラジカセを もらいました。', 'Tôi được bố cho cái đài cát-xét.'),
    (7, 'テープレコーダー', '', 'máy ghi âm băng', 'テープレコーダーで 日本語[にほんご]を 勉強[べんきょう]します。', 'Tôi học tiếng Nhật bằng máy ghi âm.'),
    (8, '薄[うす]い', 'BẠC', 'mỏng, nhạt', 'この 辞書[じしょ]は 薄[うす]いです。', 'Cuốn từ điển này mỏng.'),
    (8, '小[ちい]さな', 'TIỂU', 'nhỏ (chỉ đứng trước danh từ)', '小[ちい]さな うちですね。', 'Ngôi nhà nhỏ nhỉ.'),
    (8, 'こんな', '', 'như thế này', 'こんな かばんは 便利[べんり]です。', 'Chiếc cặp như thế này tiện.'),
    (9, 'ギター', '', 'đàn ghi-ta', '私[わたし]は ギターが 好[す]きです。', 'Tôi thích đàn ghi-ta.'),
    (9, 'なぜ', '', 'tại sao (trang trọng hơn どうして)', 'なぜ 日本語[にほんご]を 勉強[べんきょう]しますか。', 'Tại sao bạn học tiếng Nhật?'),
    (9, '家庭[かてい]', 'GIA ĐÌNH', 'gia đình, tổ ấm', '家庭[かてい]の 料理[りょうり]が 好[す]きです。', 'Tôi thích món ăn gia đình.'),
    (10, 'など', '', 'vân vân (đi với や)', '机[つくえ]の 上[うえ]に 本[ほん]や ペンなどが あります。', 'Trên bàn có sách, bút, v.v.'),
    (10, 'ストーブ', '', 'lò sưởi', '部屋[へや]に ストーブが あります。', 'Trong phòng có lò sưởi.'),
    (10, 'マッチ', '', 'que diêm', '箱[はこ]の 中[なか]に マッチが あります。', 'Trong hộp có diêm.'),
    (10, '洋服[ようふく]', 'DƯƠNG PHỤC', 'âu phục, quần áo kiểu Tây', 'あそこに 洋服[ようふく]の 店[みせ]が あります。', 'Đằng kia có cửa hàng quần áo.'),
    (11, 'カップ', '', 'cái tách, cốc có quai', 'カップを 二[ふた]つ 買[か]いました。', 'Tôi đã mua hai cái tách.'),
    (11, 'フィルム', '', 'cuộn phim', 'フィルムを 三本[さんぼん] ください。', 'Cho tôi ba cuộn phim.'),
    (11, 'キロ', '', 'ki-lô (gam, mét)', 'うちから 会社[かいしゃ]まで 五[ご]キロです。', 'Từ nhà tới công ty 5 km.'),
    (11, '大勢[おおぜい]', 'ĐẠI THẾ', 'đông người', '教室[きょうしつ]に 学生[がくせい]が 大勢[おおぜい] います。', 'Trong lớp có đông học sinh.'),
    (12, '弱[よわ]い', 'NHƯỢC', 'yếu', '兄[あに]より 私[わたし]の ほうが 弱[よわ]いです。', 'Tôi yếu hơn anh trai.'),
    (13, '飴[あめ]', 'DI', 'kẹo', '甘[あま]い 飴[あめ]が ほしいです。', 'Tôi muốn kẹo ngọt.'),
    (13, 'さあ', '', 'nào (rủ làm việc gì)', 'さあ、行[い]きましょう。', 'Nào, đi thôi.'),
    (13, 'では', '', 'vậy thì', 'では、これに します。', 'Vậy tôi chọn cái này.'),
    (13, 'それでは', '', 'vậy thì (trang trọng)', 'それでは、始[はじ]めましょう。', 'Vậy chúng ta bắt đầu nhé.'),
    (16, 'たて', '', 'chiều dọc', 'この 紙[かみ]は たてが 長[なが]くて、よこが 短[みじか]いです。', 'Tờ giấy này dọc dài, ngang ngắn.'),
    (17, '無[な]くす', 'VÔ', 'làm mất', 'パスポートを 無[な]くさないで ください。', 'Xin đừng làm mất hộ chiếu.'),
    (19, 'だんだん', '', 'dần dần', 'だんだん 寒[さむ]く なりました。', 'Trời đã lạnh dần.'),
    (21, 'でも', '', 'nhưng', '高[たか]いです。でも、いいと 思[おも]います。', 'Đắt. Nhưng tôi nghĩ là tốt.'),
    (23, '消[き]える', 'TIÊU', 'tắt, biến mất', 'この ボタンを 押[お]すと、電気[でんき]が 消[き]えます。', 'Bấm nút này thì đèn tắt.'),
]

ADDED = {surface(w[1]) for w in WORDS}

# bài Minna -> (tiêu đề, giải thích, [(câu, romaji, dịch)], câu hỏi theo cú pháp của extra_n5_minna)
GRAMMAR = {
    4: ('〜ごろ: khoảng (thời điểm)',
        'Đặt sau giờ, ngày, tháng, năm để nói thời điểm ước chừng. Trợ từ に sau ごろ có thể bỏ. Nói độ dài thời gian thì không dùng ごろ.',
        [('七時[しちじ]ごろ 起[お]きます。', 'Shichi-ji goro okimasu.', 'Tôi dậy khoảng 7 giờ.'),
         ('何時[なんじ]ごろ 寝[ね]ますか。', 'Nan-ji goro nemasu ka.', 'Bạn ngủ khoảng mấy giờ?')],
        """
        毎晩[まいばん] 十一時[じゅういちじ]＿＿ 寝[ね]ます。 | ごろ / から / まで | ごろ: khoảng 11 giờ.
        「何時[なんじ]ごろ 帰[かえ]りますか。」「＿＿。」 | 六時[ろくじ]ごろです / 六[むっ]つです / 六人[ろくにん]です | Hỏi thời điểm thì trả lời bằng giờ.
        """),
    13: ('N に します: chọn, quyết định',
         'Dùng khi chọn một thứ trong nhiều thứ, hay gặp khi gọi món. Hỏi: 何[なに]に しますか.',
         [('私[わたし]は カレーに します。', 'Watashi wa karee ni shimasu.', 'Tôi chọn món cà ri.'),
          ('飲[の]み物[もの]は 何[なに]に しますか。', 'Nomimono wa nani ni shimasu ka.', 'Đồ uống bạn chọn gì?')],
         """
         「何[なに]に しますか。」「コーヒー＿＿ します。」 | に / を / で | Chọn thứ gì thì dùng N に します.
         店[みせ]で 料理[りょうり]を 決[き]めました。「私[わたし]は すし＿＿。」 | に します / が います / へ 行[い]きます | すしに します: tôi chọn sushi.
         """),
}


def add(minna, words):
    for n, lesson in minna.items():
        if n in GRAMMAR:
            title, explain, examples, quizzes = GRAMMAR[n]
            rows = ''.join(f'<div lang="ja">{ruby(ja)}</div><div>{ro}</div><div>{vi}</div>' for ja, ro, vi in examples)
            lesson['blocks'] += [_html(f'<section><h2>{title}</h2><p>{ruby(explain)}</p>{rows}<p>{NOTE}</p></section>'),
                                 *_quizzes(lesson['id'], quizzes)]
        items = [{'jp': ruby(spec), 'word': surface(spec), 'reading': reading(spec), 'hanviet': hanviet, 'tags': [],
                  'meaning': meaning, 'example': ruby(example), 'exampleVi': vi, 'note': ''}
                 for num, spec, hanviet, meaning, example, vi in WORDS if num == n]
        if items:
            lesson['blocks'] += [_html(f'<h2>Từ bổ sung</h2><p>{NOTE}</p>'), {'t': 'words', 'items': items}]
            words += [dict(w, lesson=lesson['id']) for w in items]
