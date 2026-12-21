"""Kanji N4 bổ sung: 23 chữ có trong bảng "150 Kanji N4" của NihongoFree nhưng chưa có bài riêng ở N4 lẫn N5.
Nội dung do trợ lý soạn (không lấy từ trang gốc) nên cần đối chiếu từ điển khi nghi ngờ.
Cú pháp từ: "雪国[ゆきぐに]" = chữ Hán kèm cách đọc trong ngoặc vuông; phần kana đi sau giữ nguyên (okurigana)."""
import hashlib
import html
import re

# (chữ, số nét, Hán Việt, nghĩa, âm On, âm Kun, [(từ, nghĩa)], mẹo nhớ, cách viết)
GROUPS = [
    ('bo-sung-1', 'Kanji N4 bổ sung 1: thiên nhiên và nơi ở (雪 林 森 池 石 草 村 市)', [
        ('雪', 11, 'TUYẾT', 'tuyết', ['セツ'], ['ゆき'],
         [('雪[ゆき]', 'tuyết'), ('大雪[おおゆき]', 'tuyết lớn'), ('雪国[ゆきぐに]', 'xứ tuyết')],
         'Phía trên là bộ mưa 雨, phía dưới là cây chổi ヨ quét tuyết.', 'Viết phần 雨 ở trên trước, rồi viết phần ヨ ở dưới.'),
        ('林', 8, 'LÂM', 'rừng thưa', ['リン'], ['はやし'],
         [('林[はやし]', 'rừng thưa'), ('森林[しんりん]', 'rừng, rừng rậm'), ('小林[こばやし]', 'Kobayashi (họ)')],
         'Hai cây 木 đứng cạnh nhau thành rừng thưa.', 'Viết 木 bên trái trước, rồi 木 bên phải.'),
        ('森', 12, 'SÂM', 'rừng rậm', ['シン'], ['もり'],
         [('森[もり]', 'khu rừng'), ('森林[しんりん]', 'rừng, rừng rậm'), ('青森[あおもり]', 'Aomori (tỉnh)')],
         'Ba cây 木 xếp lại thành rừng rậm. Hai cây là 林, ba cây là 森.', 'Viết 木 ở trên trước, rồi hai chữ 木 ở dưới từ trái sang phải.'),
        ('池', 6, 'TRÌ', 'ao', ['チ'], ['いけ'],
         [('池[いけ]', 'cái ao'), ('電池[でんち]', 'pin'), ('池袋[いけぶくろ]', 'Ikebukuro (khu phố Tokyo)')],
         'Bộ nước 氵 bên trái và 也 bên phải: chỗ có nước là cái ao.', 'Viết 氵 trước, rồi 也.'),
        ('石', 5, 'THẠCH', 'đá', ['セキ', 'シャク', 'コク'], ['いし'],
         [('石[いし]', 'hòn đá'), ('宝石[ほうせき]', 'đá quý'), ('石油[せきゆ]', 'dầu mỏ')],
         'Vách núi 厂 và một viên đá 口 lăn xuống dưới.', 'Viết nét ngang, nét phẩy của 厂 trước, rồi ô vuông 口 ở dưới.'),
        ('草', 9, 'THẢO', 'cỏ', ['ソウ'], ['くさ'],
         [('草[くさ]', 'cỏ'), ('草原[そうげん]', 'thảo nguyên'), ('草花[くさばな]', 'hoa cỏ')],
         'Bộ cỏ 艹 ở trên và 早 ở dưới: cỏ mọc sớm vào buổi sáng.', 'Viết bộ 艹 ở trên trước, rồi 早 ở dưới.'),
        ('村', 7, 'THÔN', 'làng', ['ソン'], ['むら'],
         [('村[むら]', 'ngôi làng'), ('村人[むらびと]', 'dân làng'), ('農村[のうそん]', 'nông thôn')],
         'Cây 木 và 寸: nơi có cây cối, nhà cửa là làng quê.', 'Viết 木 bên trái trước, rồi 寸 bên phải.'),
        ('市', 5, 'THỊ', 'thành phố, chợ', ['シ'], ['いち'],
         [('市[し]', 'thành phố'), ('市場[いちば]', 'chợ'), ('市役所[しやくしょ]', 'tòa thị chính')],
         'Chữ 市 là nơi người ta tụ họp mua bán, tức chợ và thành phố.', 'Viết nét chấm và nét ngang trên cùng, rồi phần 巾: nét sổ trái, nét ngang gập móc, nét sổ giữa viết cuối.'),
    ]),
    ('bo-sung-2', 'Kanji N4 bổ sung 2: hành động hằng ngày (民 洗 払 閉 乗 降 忘 宿)', [
        ('洗', 9, 'TẨY', 'rửa', ['セン'], ['あら.う'],
         [('洗[あら]う', 'rửa'), ('洗濯[せんたく]', 'giặt giũ'), ('お手洗[てあら]い', 'nhà vệ sinh')],
         'Bộ nước 氵 và 先: dùng nước rửa trước khi làm việc khác.', 'Viết 氵 trước, rồi 先.'),
        ('払', 5, 'PHẤT', 'trả (tiền)', ['フツ'], ['はら.う'],
         [('払[はら]う', 'trả tiền'), ('支払[しはら]い', 'sự thanh toán'), ('払[はら]い戻[もど]す', 'hoàn tiền')],
         'Bộ tay 扌 bên trái: đưa tiền ra bằng tay là trả tiền.', 'Viết 扌 trước, rồi phần 厶 bên phải.'),
        ('閉', 11, 'BẾ', 'đóng', ['ヘイ'], ['し.める', 'し.まる', 'と.じる'],
         [('閉[し]める', 'đóng (cửa)'), ('閉[し]まる', 'đóng (cửa tự đóng)'), ('閉店[へいてん]', 'đóng cửa hàng')],
         'Bộ cửa 門 với then cài 才 ở giữa: cửa đã cài then là cửa đóng.', 'Viết 門 trước (ôm bên ngoài), rồi 才 ở giữa.'),
        ('乗', 9, 'THỪA', 'lên (xe), cưỡi', ['ジョウ'], ['の.る', 'の.せる'],
         [('乗[の]る', 'lên (xe, tàu)'), ('乗[の]り物[もの]', 'phương tiện giao thông'), ('乗客[じょうきゃく]', 'hành khách')],
         'Người đứng trên cây (cỗ xe): lên xe, cưỡi lên.', 'Viết nét phẩy đầu rồi phần trên, sau đó phần ở giữa và nét dưới cùng.'),
        ('降', 10, 'GIÁNG', 'xuống, rơi (mưa)', ['コウ'], ['お.りる', 'ふ.る'],
         [('降[ふ]る', 'rơi (mưa, tuyết)'), ('降[お]りる', 'xuống (xe)'), ('以降[いこう]', 'từ… trở đi')],
         'Bộ đồi 阝 bên trái và phần bên phải đi xuống: từ trên cao đi xuống.', 'Viết 阝 trước, rồi phần bên phải từ trên xuống.'),
        ('忘', 7, 'VONG', 'quên', ['ボウ'], ['わす.れる'],
         [('忘[わす]れる', 'quên'), ('忘[わす]れ物[もの]', 'đồ bỏ quên'), ('忘年会[ぼうねんかい]', 'tiệc tất niên')],
         '亡 (mất) ở trên và 心 (tâm) ở dưới: tâm trí đã mất đi điều đó là quên.', 'Viết 亡 ở trên trước, rồi 心 ở dưới.'),
        ('宿', 11, 'TÚC', 'trọ, ở trọ', ['シュク'], ['やど', 'やど.る'],
         [('宿[やど]', 'nhà trọ'), ('宿題[しゅくだい]', 'bài tập về nhà'), ('民宿[みんしゅく]', 'nhà dân cho thuê trọ')],
         'Dưới mái nhà 宀 có người 亻 nằm nghỉ: chỗ trọ qua đêm.', 'Viết mái nhà 宀 trước, rồi 亻 và phần 百 ở dưới.'),
        ('民', 5, 'DÂN', 'dân, người dân', ['ミン'], ['たみ'],
         [('国民[こくみん]', 'người dân, quốc dân'), ('市民[しみん]', 'dân thành phố'), ('民族[みんぞく]', 'dân tộc')],
         'Chữ 民 hay đi sau tên nơi chốn để chỉ người dân ở đó (国民, 市民).', 'Viết phần khung phía trên trước, rồi nét ngang, nét sổ hất và cuối cùng là nét móc nghiêng.'),
    ]),
    ('bo-sung-3', 'Kanji N4 bổ sung 3: tính chất và nơi chốn (遠 軽 弱 暗 低 都 便)', [
        ('遠', 13, 'VIỄN', 'xa', ['エン', 'オン'], ['とお.い'],
         [('遠[とお]い', 'xa'), ('遠足[えんそく]', 'chuyến dã ngoại'), ('遠慮[えんりょ]', 'ngại, khách khí')],
         'Bộ đường đi 辶 và phần 袁: đi một quãng đường xa.', 'Viết phần 袁 trước, nét dài 辶 viết sau cùng.'),
        ('軽', 12, 'KHINH', 'nhẹ', ['ケイ'], ['かる.い'],
         [('軽[かる]い', 'nhẹ'), ('軽食[けいしょく]', 'bữa ăn nhẹ'), ('軽自動車[けいじどうしゃ]', 'xe ô tô cỡ nhỏ')],
         'Bộ xe 車 bên trái: xe chở ít hàng thì nhẹ.', 'Viết 車 bên trái trước, rồi phần bên phải.'),
        ('弱', 10, 'NHƯỢC', 'yếu', ['ジャク'], ['よわ.い', 'よわ.る'],
         [('弱[よわ]い', 'yếu'), ('弱点[じゃくてん]', 'điểm yếu'), ('弱火[よわび]', 'lửa nhỏ')],
         'Hai cây cung 弓 mềm yếu đứng cạnh nhau.', 'Viết 弓 bên trái trước, rồi 弓 bên phải, bên trong mỗi 弓 có hai nét chấm.'),
        ('暗', 13, 'ÁM', 'tối', ['アン'], ['くら.い'],
         [('暗[くら]い', 'tối'), ('暗記[あんき]', 'học thuộc lòng'), ('暗号[あんごう]', 'mật mã')],
         'Mặt trời 日 và 音 (âm thanh): trời tối chỉ còn nghe thấy tiếng.', 'Viết 日 bên trái trước, rồi 音 bên phải.'),
        ('低', 7, 'ĐÊ', 'thấp', ['テイ'], ['ひく.い'],
         [('低[ひく]い', 'thấp'), ('最低[さいてい]', 'thấp nhất, tệ nhất'), ('低下[ていか]', 'sự giảm sút')],
         'Bộ người 亻 và 氐: người ở vị trí thấp.', 'Viết 亻 trước, rồi phần 氐 bên phải.'),
        ('都', 11, 'ĐÔ', 'thủ đô, đô thị', ['ト', 'ツ'], ['みやこ'],
         [('東京都[とうきょうと]', 'thủ đô Tokyo'), ('都合[つごう]', 'hoàn cảnh, sự thuận tiện'), ('都市[とし]', 'đô thị')],
         'Bộ ấp 阝 ở bên phải chỉ nơi chốn, phần 者 bên trái: nơi nhiều người sống là đô thị.', 'Viết 者 bên trái trước, rồi 阝 bên phải.'),
        ('便', 9, 'TIỆN', 'tiện lợi, thư từ', ['ベン', 'ビン'], ['たよ.り'],
         [('便利[べんり]', 'tiện lợi'), ('不便[ふべん]', 'bất tiện'), ('郵便[ゆうびん]', 'bưu điện, thư từ')],
         'Người 亻 đổi (更) cách làm cho dễ hơn là tiện lợi.', 'Viết 亻 trước, rồi phần 更 bên phải.'),
    ]),
]

_RUBY = re.compile(r'([\u4e00-\u9fff々]+)\[([^\]]+)\]')


def ruby(spec):
    return _RUBY.sub(lambda m: f'<ruby>{m.group(1)}<rt>{m.group(2)}</rt></ruby>', spec)


def surface(spec):
    return _RUBY.sub(lambda m: m.group(1), spec)


def reading(spec):
    return _RUBY.sub(lambda m: m.group(2), spec)


def _kanji(lid, row):
    ch, strokes, hv, meaning, on, kun, words, mnemonic, writing = row
    return {'char': ch, 'strokes': f'{strokes} nét', 'hanviet': hv, 'meaning': meaning, 'on': on, 'kun': kun,
            'words': [{'jp': ruby(w), 'meaning': m} for w, m in words],
            'notes': {'Mẹo nhớ': mnemonic, 'Cách viết': writing}, 'lesson': lid}


def _options(correct, pool, i):
    """Bốn đáp án khác nhau, đáp án đúng đặt ở vị trí i % 4."""
    wrong = []
    for k in range(1, len(pool) * 2):
        c = pool[(i + k) % len(pool)]
        if c != correct and c not in wrong:
            wrong.append(c)
        if len(wrong) == 3:
            break
    assert len(wrong) == 3, (correct, pool)
    pos = i % 4
    return wrong[:pos] + [correct] + wrong[pos:], pos


def _quiz(lid, i, row, rows):
    ch, _, hv, meaning, on, kun, words, _, _ = row
    if i % 2 == 0:  # câu hỏi cách đọc của một từ ghép (hoặc từ có okurigana)
        spec, vi = words[1] if len(words) > 1 else words[0]
        correct = reading(spec)
        pool = [reading(w[0]) for r in rows for w in r[6]]
        q = f'「{html.escape(surface(spec))}」đọc là（ ）'
        explain = f'「{surface(spec)}」 đọc là {correct}, nghĩa là “{vi}”.'
    else:  # câu hỏi nghĩa của chữ Hán
        correct = meaning
        pool = [r[3] for r in rows]
        q = f'Kanji 「{ch}」 (Hán Việt: {hv}) nghĩa là gì?'
        explain = f'{ch} ({hv}) nghĩa là “{meaning}”. Âm On: {"・".join(on)}; âm Kun: {"・".join(kun)}.'
    opts, pos = _options(correct, list(dict.fromkeys(pool)), i)
    qid = hashlib.md5((lid + q + ''.join(opts)).encode()).hexdigest()[:12]
    return {'t': 'quiz', 'id': qid, 'q': q, 'options': [{'html': html.escape(o), 'correct': k == pos} for k, o in enumerate(opts)],
            'explain': explain}


def lessons():
    out = []
    for suffix, title, rows in GROUPS:
        lid = 'kanji-n4__' + suffix
        intro = ('<section><h2>Bài bổ sung</h2><p>Các chữ này nằm trong bảng “150 Kanji N4” nhưng chưa có bài riêng ở bộ tài liệu '
                 'đã tải. Nội dung do trợ lý soạn bổ sung, hãy đối chiếu từ điển nếu thấy nghi ngờ.</p></section>')
        blocks = [{'t': 'html', 'html': intro}, {'t': 'kanji', 'items': [_kanji(lid, r) for r in rows]}]
        blocks += [_quiz(lid, i, r, rows) for i, r in enumerate(rows)]
        out.append({'id': lid, 'title': title, 'category': 'kanji', 'blocks': blocks})
    return out


if __name__ == '__main__':
    got = ''.join(r[0] for _, _, rows in GROUPS for r in rows)
    want = '雪林森池石草民洗払閉乗降忘宿遠軽弱暗低村市都便'
    assert sorted(got) == sorted(want) and len(set(got)) == 23, (got, want)
    for l in lessons():
        for b in l['blocks']:
            if b['t'] == 'quiz':
                assert sum(o['correct'] for o in b['options']) == 1 and len({o['html'] for o in b['options']}) == 4, b
    print('OK', len(got), 'kanji')
