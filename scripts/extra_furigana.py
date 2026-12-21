"""Thêm furigana vào đề thi đầy đủ cho những chữ Hán khóa học chưa dạy, như đề JLPT thật làm với chữ ngoài cấp.

Không đụng vào phần gạch chân (đang bị hỏi) và đáp án của mondai “Cách viết” (chính chữ Hán là câu trả lời).
READINGS dùng chung cho mọi cấp.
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
豊富:ほうふ 記憶:きおく 新鮮:しんせん 周:まわ 憧:あこが 含:ふく 超:こ 街灯:がいとう 具体例:ぐたいれい 維持:いじ 姿勢:しせい 指摘:してき 成功:せいこう 誰:だれ
混乱:こんらん 余裕:よゆう 佐藤課長:さとうかちょう 暮:く 一人暮:ひとりぐ 祖母:そぼ 隠:かく 返却:へんきゃく 腰:こし 体操:たいそう 筋肉:きんにく 鍛:きた 駐輪場:ちゅうりんじょう
崩:くず 肌触:はだざわ 陶芸家:とうげいか 他:ほか 型:かた 形:かたち 冷凍食品:れいとうしょくひん 旬:しゅん 家計簿:かけいぼ 例文:れいぶん 鈴木:すずき 植:う 一般的:いっぱんてき
星:ほし 倉庫:そうこ 詰:つ 名簿:めいぼ 豪華:ごうか 海沿:うみぞ 綺麗:きれい 沿道:えんどう 珍:めずら 店舗:てんぽ 肘掛:ひじか 列車:れっしゃ 眺:なが 湯:ゆ
温:あたた
客:きゃく 卒業証明書:そつぎょうしょうめいしょ 種類:しゅるい 支店:してん 節約:せつやく 充電:じゅうでん 機種:きしゅ 滑走路:かっそうろ 市役所:しやくしょ
洗濯物:せんたくもの 役:やく 客様用:きゃくさまよう 様子:ようす 迷:まよ 高速道路:こうそくどうろ 奥様:おくさま 営業時間:えいぎょうじかん 営業:えいぎょう 燃:も 容器:ようき 週末:しゅうまつ
皆様:みなさま 途中:とちゅう 黙:だま 仮:かり 検索:けんさく 粗大:そだい 和菓子屋:わがしや 与:あた 大川様:おおかわさま 責:せ 反省:はんせい 可能性:かのうせい
状態:じょうたい 振:ふ 再起動:さいきどう 管理費:かんりひ 申請書:しんせいしょ 貼:は 再確認:さいかくにん 振動:しんどう 帰省:きせい 自宅:じたく 布製:ぬのせい 額:がく 山田様:やまださま
環境:かんきょう 基本的:きほんてき 身:み 管理:かんり 宅配:たくはい 客様各位:きゃくさまかくい 良:よ 求:もと 週末会員:しゅうまつかいいん 利用申請書:りようしんせいしょ 成績証明書:せいせきしょうめいしょ
自己:じこ 専門:せんもん 半額近:はんがくちか 半額以下:はんがくいか 充電器:じゅうでんき 性能:せいのう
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
