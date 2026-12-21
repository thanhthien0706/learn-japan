"""Thêm furigana vào đề thi đầy đủ cho những chữ Hán khóa học chưa dạy, như đề JLPT thật làm với chữ ngoài cấp.

Không đụng vào phần gạch chân (đang bị hỏi) và đáp án của mondai “Cách viết” (chính chữ Hán là câu trả lời).
Build sẽ dừng nếu còn chữ chưa dạy mà thiếu cách đọc ở đây.
"""
import re

KANJI = re.compile('[一-龯々]')
READINGS = dict(x.split(':') for x in '''
一度:いちど 乾杯:かんぱい 京都:きょうと 会議室:かいぎしつ 保険証:ほけんしょう 具:ぐ 大阪:おおさか 奥:おく 学生証:がくせいしょう
客様:きゃくさま 家賃:やちん 徒歩:とほ 思:おも 払:はら 掃除:そうじ 描:か 早:はや 東京:とうきょう 様:さま 機械:きかい 漢字:かんじ
焼:や 片付:かたづ 確認:かくにん 筆:ふで 練習:れんしゅう 肩:かた 英語:えいご 豆腐:とうふ 資料:しりょう 走:はし 身長:しんちょう
迎:むか 運転免許証:うんてんめんきょしょう 集:あつ
一緒:いっしょ 上司:じょうし 乾電池:かんでんち 伝票:でんぴょう 似合:にあ 佐藤先生:さとうせんせい 例:れい 修理:しゅうり 倒:たお
制服:せいふく 刺身:さしみ 劇:げき 原稿:げんこう 商品:しょうひん 在庫:ざいこ 多目的室:たもくてきしつ 契約書:けいやくしょ 季節:きせつ
廊下:ろうか 恐:おそ 戻:もど 折:お 招待状:しょうたいじょう 指輪:ゆびわ 捨:す 提出:ていしゅつ 敬語:けいご 敷:し 昔:むかし
案内状:あんないじょう 沖縄:おきなわ 沖縄料理:おきなわりょうり 満員電車:まんいんでんしゃ 満点:まんてん 田舎:いなか 禁煙:きんえん
福岡:ふくおか 秘密:ひみつ 競争:きょうそう 第:だい 細:ほそ 絶対:ぜったい 緊張:きんちょう 締:し 職人:しょくにん 職員室:しょくいんしつ
自動販売機:じどうはんばいき 興味:きょうみ 荷物:にもつ 賛成:さんせい 載:の 過:す 邪魔:じゃま 金属:きんぞく 金閣寺:きんかくじ
鍋:なべ 陶芸:とうげい 頑張:がんば 頼:たの
'''.split())
SKIP = re.compile(r'(<ruby>.*?</ruby>|<u>.*?</u>|<[^>]+>)', re.S)


def _ruby(text, taught):
    def one(m):
        run = m.group()
        if set(run) <= taught:
            return run
        assert run in READINGS, ('thiếu cách đọc trong extra_furigana.py', run, text)
        return f'<ruby>{run}<rt>{READINGS[run]}</rt></ruby>'
    parts = SKIP.split(text)
    parts[::2] = [re.sub('[一-龯々]+', one, p) for p in parts[::2]]
    return ''.join(parts)


def add_furigana(mocks, words, kanji):
    taught = {k['char'] for k in kanji} | {'々'}
    for w in words:
        taught |= set(KANJI.findall(w['word'] + w['jp']))
    for lesson in mocks:
        part, blocks = '', []
        for b in lesson['blocks']:
            if b['t'] == 'html':
                head = re.search('<h3>(.*?)</h3>', b['html'])
                part = head.group(1) if head else part
                if 'lang="ja"' in b['html']:
                    b = dict(b, html=_ruby(b['html'], taught))
            elif b['t'] == 'quiz':  # tạo bản sao: câu nghe dùng chung với đề luyện nghe
                options = b['options'] if 'Cách viết' in part else [dict(o, html=_ruby(o['html'], taught)) for o in b['options']]
                b = dict(b, q=_ruby(b['q'], taught), options=options)
            blocks.append(b)
        lesson['blocks'] = blocks
