# Còn sót gì ở khoá N5–N3 so với OpenJLPT

Đối chiếu ngày 21/12/2026 giữa `src/data/n5`, `n4`, `n3` và `src/data/openjlpt` (commit 0d1d341).
Tính cộng dồn: mục N4 được coi là đã có nếu khoá N5 hoặc N4 có. Đề thi thử không tính là đã dạy.
Phân cấp của OpenJLPT là ước lượng, nên "thiếu" ở đây là gợi ý bổ sung, không phải lỗi chắc chắn.

## Đã bổ sung sau khi đối chiếu

N5: 49 từ (43 từ không thấy, 6 từ ngắn) và hai mẫu 〜ごろ, 〜にする đã được thêm vào các bài Minna
(`scripts/extra_n5_them.py`, do trợ lý soạn, chưa có người soát). Phần N5 bên dưới là trạng thái trước khi bổ sung.
Còn lại của N5: 164 từ chỉ xuất hiện trong bài. N4 và N3 chưa bổ sung.

## Cách đọc

- **Không thấy:** không tìm ra trong danh sách từ lẫn bài học. Cần bổ sung.
- **Chỉ xuất hiện trong bài:** có trong câu, bài đọc hoặc bài nghe nhưng không có trong danh sách từ vựng. Nên đưa vào danh sách.
- Việc khớp từ làm bằng máy (so chữ), nên có thể lẫn từ đồng âm hoặc bỏ sót cách viết khác.

## Tổng hợp

| Cấp | Từ: không thấy | Từ: chỉ trong bài | Từ ngắn cần soát tay | Kanji: không thấy | Kanji: chỉ trong bài | Ngữ pháp chưa giảng |
|---|---:|---:|---:|---:|---:|---:|
| N5 | 43 | 164 | 6 | 0 | 4 | 2 |
| N4 | 82 | 229 | 7 | 2 | 1 | 7 |
| N3 | 327 | 955 | 17 | 13 | 258 | 8 |

## Ngữ pháp chưa có bài giảng

Đã soát tay trong các bài ngữ pháp. Mẫu có thể vẫn xuất hiện trong bài đọc hoặc bài nghe.

### N5

| Mẫu | Ý nghĩa |
|---|---|
| 〜にする | chọn, quyết định |
| 〜ごろ | khoảng (thời điểm) |

### N4

| Mẫu | Ý nghĩa |
|---|---|
| 〜ていく | tiếp diễn / đi xa dần |
| 〜ても構わない | cũng được |
| 〜目 | thứ tự |
| 〜方 | cách làm |
| 〜中 | trong lúc / suốt |
| 〜ばよかった | giá mà (khoá dạy ở N3) |
| 〜おきに | cách một khoảng (khoá dạy ở N3) |

### N3

| Mẫu | Ý nghĩa |
|---|---|
| 〜にしても | dù cho |
| 〜も〜ば〜も | vừa… vừa… |
| 〜てはじめて | chỉ sau khi (chỉ có chú thích trong một bài đọc) |
| 〜てばかりいる | suốt ngày chỉ |
| 〜ぶり | sau (bấy lâu) |
| 〜づらい | khó làm |
| 〜気がする | có cảm giác |
| 〜的 | mang tính |

## N5: Kanji

**Không thấy (0):** không có

**Chỉ xuất hiện trong bài, chưa có bài Kanji (4):** 無 丈 誰 貼

## N5: Từ không thấy (43)

| Từ | Cách đọc | Nghĩa (tiếng Anh, theo nguồn) |
|---|---|---|
| 飴 | あめ | candy |
| 薄い | うすい | thin; weak |
| 大勢 | おおぜい | great number of people |
| 一昨年 | おととし | year before last |
| カップ | カップ | cup |
| 家庭 | かてい | household |
| 消える | きえる | to disappear |
| ギター | ギター | guitar |
| キロ | キロ | kilometre; kilogram |
| こっち | こっち | this person or way |
| こんな | こんな | such |
| 再来年 | さらいねん | year after next |
| 字引 | じびき | dictionary |
| ストーブ | ストーブ | heater |
| 生徒 | せいと | pupil |
| 背広 | せびろ | business suit |
| そっち | そっち | over there |
| それでは | それでは | in that situation |
| たて | たて | length; height |
| だんだん | だんだん | gradually |
| 小さな | ちいさな | little |
| ちゃわん | ちゃわん | rice bowl |
| テープ | テープ | tape |
| テープレコーダー | テープレコーダー | tape recorder |
| ナイフ | ナイフ | knife |
| 無くす | なくす | to lose something |
| なぜ | なぜ | why |
| など | など | et cetera |
| ニュース | ニュース | news |
| バター | バター | butter |
| ハンカチ | ハンカチ | handkerchief |
| フィルム | フィルム | roll of film |
| 辺 | へん | area |
| マッチ | マッチ | match |
| 夕飯 | ゆうはん | dinner |
| 洋服 | ようふく | western-style clothes |
| 弱い | よわい | weak |
| ラジオ | ラジオ | radio |
| ラジカセ | ラジカセ | radio cassette player |
| 零 | れい | zero |
| レコード | レコード | record |
| 廊下 | ろうか | corridor |
| ワイシャツ | ワイシャツ | business shirt |

## N5: Từ ngắn cần soát tay (6)

| Từ | Cách đọc | Nghĩa (tiếng Anh, theo nguồn) |
|---|---|---|
| ええ | ええ | yes |
| さあ | さあ | well… |
| ゼロ | ゼロ | zero |
| では | では | with that... |
| でも | でも | but |
| はい | はい | yes |

## N5: Từ chỉ xuất hiện trong bài (164)

| Từ | Cách đọc | Nghĩa (tiếng Anh, theo nguồn) |
|---|---|---|
| 青 | あお | blue |
| 赤 | あか | red |
| 明るい | あかるい | bright |
| 開く | あく | to open; to become open |
| あさって | あさって | day after tomorrow |
| あっち | あっち | over there |
| 後 | あと | afterwards |
| あなた | あなた | you |
| 兄 | あに | (humble) older brother |
| 姉 | あね | (humble) older sister |
| 危ない | あぶない | dangerous |
| ありがとう | ありがとう | Thank you |
| いいえ | いいえ | no |
| いかが | いかが | how |
| 一 | いち | one |
| 五つ | いつつ | five |
| 今 | いま | now |
| 意味 | いみ | meaning |
| 妹 | いもうと | (humble) younger sister |
| 嫌 | いや | unpleasant |
| 要る | いる | to need |
| 入れる | いれる | to put in |
| 生まれる | うまれる | to be born |
| 売る | うる | to sell |
| 煩い | うるさい | noisy; annoying |
| 英語 | えいご | English language |
| エレベーター | エレベーター | elevator |
| 大きな | おおきな | big |
| お母さん | おかあさん | (honorable) mother |
| 奥さん | おくさん | (honorable) wife |
| お皿 | おさら | plate; dish |
| お祖父さん | おじいさん | grandfather; male senior citizen |
| お父さん | おとうさん | (honorable) father |
| 弟 | おとうと | younger brother |
| 男 | おとこ | man |
| 男の子 | おとこのこ | boy |
| 一昨日 | おととい | day before yesterday |
| 同じ | おなじ | same |
| お兄さん | おにいさん | (honorable) older brother |
| お姉さん | おねえさん | (honorable) older sister |
| おばあさん | おばあさん | grandmother; female senior-citizen |
| おはよう | おはよう | (abbreviation) Good morning |
| おまわりさん | おまわりさん | friendly term for policeman |
| 女 | おんな | woman |
| 女の子 | おんなのこ | girl |
| 外国 | がいこく | foreign country |
| カメラ | カメラ | camera |
| カレー | カレー | curry |
| かわいい | かわいい | cute |
| 漢字 | かんじ | Chinese character |
| 黄色 | きいろ | yellow |
| 切る | きる | to cut |
| ください | ください | please |
| 曇る | くもる | to become cloudy; to become dim |
| 暗い | くらい | gloomy |
| クラス | クラス | class |
| グラム | グラム | gram |
| 黒 | くろ | black |
| 結構 | けっこう | splendid; enough |
| 結婚 | けっこん | marriage |
| 五 | ご | five |
| 声 | こえ | voice |
| 九つ | ここのつ | nine |
| ごちそうさま | ごちそうさま | feast |
| 言葉 | ことば | word; language |
| コピーする | コピーする | to copy |
| 困る | こまる | to be worried |
| 咲く | さく | to bloom |
| 作文 | さくぶん | composition; writing |
| 差す | さす | to stretch out hands; to raise an umbrella |
| 三 | さん | three |
| しかし | しかし | however |
| 自動車 | じどうしゃ | automobile |
| 死ぬ | しぬ | to die |
| 自分 | じぶん | oneself |
| 閉まる | しまる | to close; to be closed |
| シャワー | シャワー | shower |
| 十 | じゅう | ten |
| 白 | しろ | white |
| 新聞 | しんぶん | newspaper |
| スリッパ | スリッパ | slippers |
| 洗濯 | せんたく | washing |
| 掃除 | そうじ | to clean; to sweep |
| そうして | そうして | and |
| たばこ | たばこ | tobacco; cigarettes |
| たぶん | たぶん | probably |
| 誰 | だれ | who |
| 違う | ちがう | to differ |
| 地図 | ちず | map |
| ちょうど | ちょうど | exactly |
| 次 | つぎ | next |
| 着く | つく | to arrive at |
| 強い | つよい | powerful |
| テーブル | テーブル | table |
| 出かける | でかける | to go out |
| 手紙 | てがみ | letter |
| できる | できる | to be able to |
| 戸 | と | Japanese style door |
| どうも | どうも | thanks |
| 所 | ところ | place |
| 年 | とし | year |
| どっち | どっち | which |
| どなた | どなた | who |
| 飛ぶ | とぶ | to fly; to hop |
| 夏休み | なつやすみ | summer holiday |
| 七つ | ななつ | seven |
| 名前 | なまえ | name |
| 並べる | ならべる | to line up; to set up |
| 二 | に | two |
| 荷物 | にもつ | luggage |
| 走る | はしる | to run |
| 二十歳 | はたち | 20 years old; 20th year |
| 八 | はち | eight |
| 話 | はなし | talk; story |
| 早い | はやい | early |
| 速い | はやい | quick |
| 貼る | はる | to stick |
| 晴れる | はれる | to be sunny |
| 晩 | ばん | evening |
| 番号 | ばんごう | number |
| 晩御飯 | ばんごはん | evening meal |
| 半分 | はんぶん | half minute |
| 引く | ひく | to pull |
| 一つ | ひとつ | one |
| 一月 | ひとつき | one month |
| 昼御飯 | ひるごはん | midday meal |
| プール | プール | swimming pool |
| フォーク | フォーク | fork |
| 二つ | ふたつ | two |
| ふろ | ふろ | bath |
| 文章 | ぶんしょう | sentence; text |
| ページ | ページ | page |
| ポケット | ポケット | pocket |
| 欲しい | ほしい | want |
| ポスト | ポスト | post |
| 細い | ほそい | thin |
| ボタン | ボタン | button |
| 毎朝 | まいあさ | every morning |
| 毎月 | まいげつ | every month |
| 毎晩 | まいばん | every night |
| 丸い | まるい | round; circular |
| 万 | まん | ten thousand |
| 万年筆 | まんねんひつ | fountain pen |
| 見せる | みせる | to show |
| 三つ | みっつ | three |
| みんな | みんな | everyone |
| 六つ | むっつ | six |
| 村 | むら | village |
| メートル | メートル | metre |
| もう一度 | もういちど | again |
| 物 | もの | thing |
| 門 | もん | gate |
| 問題 | もんだい | problem |
| 八百屋 | やおや | greengrocer |
| 八つ | やっつ | eight |
| やる | やる | to do |
| 夕方 | ゆうがた | evening |
| 昨夜 | ゆうべ | last night |
| 四つ | よっつ | four |
| りっぱ | りっぱ | splendid |
| 練習 | れんしゅう | to practice |
| 六 | ろく | six |
| 私 | わたくし | (humble) I; myself |
| 悪い | わるい | bad |

## N4: Kanji

**Không thấy (2):** 凄 痩

**Chỉ xuất hiện trong bài, chưa có bài Kanji (1):** 坊

## N4: Từ không thấy (82)

| Từ | Cách đọc | Nghĩa (tiếng Anh, theo nguồn) |
|---|---|---|
| 赤ん坊 | あかんぼう | baby |
| アクセサリー | アクセサリー | accessory |
| 浅い | あさい | shallow; superficial |
| アナウンサー | アナウンサー | announcer |
| アフリカ | アフリカ | Africa |
| アルコール | アルコール | alcohol |
| いじめる | いじめる | to tease |
| 植える | うえる | to plant; to grow |
| 打つ | うつ | to hit |
| オートバイ | オートバイ | motorcycle |
| 億 | おく | one hundred million |
| 贈り物 | おくりもの | gift |
| 泳ぎ方 | およぎかた | way of swimming |
| ガソリンスタンド | ガソリンスタンド | petrol station |
| 堅い | かたい | hard |
| かっこう | かっこう | appearance |
| 彼ら | かれら | they |
| 技術 | ぎじゅつ | art; technology; skill |
| 絹 | きぬ | silk |
| 下宿 | げしゅく | lodging |
| 決して | けっして | never |
| 見物 | けんぶつ | sightseeing |
| 郊外 | こうがい | outskirts |
| このあいだ | このあいだ | the other day; recently |
| このごろ | このごろ | these days; nowadays |
| コンピュータ | コンピュータ | computer |
| 再来月 | さらいげつ | the month after next |
| 再来週 | さらいしゅう | the week after next |
| サラダ | サラダ | salad |
| サンダル | サンダル | sandal |
| サンドイッチ | サンドイッチ | sandwich |
| 下着 | したぎ | underwear |
| ジャム | ジャム | jam |
| 新聞社 | しんぶんしゃ | newspaper company |
| スーツケース | スーツケース | suitcase |
| スクリーン | スクリーン | screen |
| すっと | すっと | straight; all of a sudden |
| ステーキ | ステーキ | steak |
| ステレオ | ステレオ | stereo |
| すり | すり | pickpocket |
| 背中 | せなか | back of the body |
| 戦争 | せんそう | war |
| ソフト | ソフト | soft |
| それほど | それほど | to that extent |
| そんな | そんな | that sort of |
| そんなに | そんなに | so much; like that |
| タイプ | タイプ | type; style |
| たまに | たまに | occasionally |
| 為 | ため | in order to |
| だめ | だめ | no good |
| 捕まえる | つかまえる | to seize |
| テキスト | テキスト | text; text book |
| 適当 | てきとう | suitability |
| 手袋 | てぶくろ | glove |
| 電報 | でんぽう | telegram |
| 展覧会 | てんらんかい | exhibition |
| とうとう | とうとう | finally; after all |
| とこや | とこや | barber |
| どんどん | どんどん | more and more |
| 二階建て | にかいだて | two storied |
| ぬれる | ぬれる | to get wet |
| 倍 | ばい | double |
| はず | はず | it should be so |
| ハンドバッグ | ハンドバッグ | handbag |
| ひげ | ひげ | beard |
| 飛行場 | ひこうじょう | airport |
| 非常に | ひじょうに | extremely |
| ひどい | ひどい | awful |
| ファックス | ファックス | fax |
| 舟 | ふね | ship |
| 文学 | ぶんがく | literature |
| 僕 | ぼく | I (used by males) |
| まず | まず | first of all |
| もし | もし | if |
| もちろん | もちろん | of course |
| もっとも | もっとも | extremely |
| 木綿 | もめん | cotton |
| 痩せる | やせる | to become thin |
| 柔らかい | やわらかい | soft |
| 夢 | ゆめ | dream |
| ワープロ | ワープロ | word processor |
| 割合 | わりあい | rate; ratio; percentage |

## N4: Từ ngắn cần soát tay (7)

| Từ | Cách đọc | Nghĩa (tiếng Anh, theo nguồn) |
|---|---|---|
| あ | あ | Ah |
| ああ | ああ | like that |
| うん | うん | (informal) yes |
| こう | こう | this way |
| そう | そう | really |
| ビル | ビル | building or bill |
| ベル | ベル | bell |

## N4: Từ chỉ xuất hiện trong bài (229)

| Từ | Cách đọc | Nghĩa (tiếng Anh, theo nguồn) |
|---|---|---|
| 合う | あう | to match |
| 空く | あく | to open; to become empty |
| アジア | アジア | Asia |
| 遊び | あそび | play |
| アメリカ | アメリカ | America |
| 謝る | あやまる | to apologize |
| アルバイト | アルバイト | part-time job |
| あんな | あんな | such |
| 以下 | いか | less than |
| 医学 | いがく | medical science |
| 生きる | いきる | to live |
| 意見 | いけん | opinion |
| 石 | いし | stone |
| 一度 | いちど | once |
| いっぱい | いっぱい | full |
| 糸 | いと | thread |
| 以内 | いない | within |
| 田舎 | いなか | countryside |
| 受付 | うけつけ | receipt |
| 動く | うごく | to move |
| うそ | うそ | a lie |
| 美しい | うつくしい | beautiful |
| 写す | うつす | to copy or photograph |
| 移る | うつる | to move house or transfer |
| 腕 | うで | arm |
| 裏 | うら | reverse side |
| 運転 | うんてん | to drive |
| 運転手 | うんてんしゅ | driver |
| エスカレーター | エスカレーター | escalator |
| 枝 | えだ | branch; twig |
| おいでになる | おいでになる | (respectful) to be |
| おかげ | おかげ | owing to |
| おかしい | おかしい | strange or funny |
| お金持ち | おかねもち | rich man |
| 起す | おこす | to wake |
| 行う | おこなう | to do |
| お嬢さん | おじょうさん | young lady |
| お宅 | おたく | (polite) your house |
| 夫 | おっと | husband |
| 音 | おと | sound; note |
| 踊り | おどり | a dance |
| 踊る | おどる | to dance |
| 思う | おもう | to think; to feel |
| おもちゃ | おもちゃ | toy |
| 表 | おもて | the front |
| 親 | おや | parents |
| 折る | おる | to break or to fold |
| 折れる | おれる | to break or be folded |
| 終わり | おわり | the end |
| 会場 | かいじょう | assembly hall or meeting place |
| 会話 | かいわ | conversation |
| 帰り | かえり | return |
| 飾る | かざる | to decorate |
| ガソリン | ガソリン | petrol |
| 形 | かたち | shape |
| 家内 | かない | housewife |
| 壁 | かべ | wall |
| かまう | かまう | to mind |
| ガラス | ガラス | a glass pane |
| 乾く | かわく | to get dry |
| 代わり | かわり | substitute; alternate |
| 関係 | かんけい | relationship |
| 気 | き | spirit; mood |
| 機会 | きかい | opportunity |
| 汽車 | きしゃ | steam train |
| 季節 | きせつ | season |
| 気分 | きぶん | mood |
| 君 | きみ | (informal) You (used by men towards women) |
| 客 | きゃく | guest; customer |
| 教会 | きょうかい | church |
| 競争 | きょうそう | competition |
| 興味 | きょうみ | an interest |
| 草 | くさ | grass |
| 雲 | くも | cloud |
| 毛 | け | hair or fur |
| 経験 | けいけん | to experience |
| ケーキ | ケーキ | cake |
| けれど | けれど | however |
| 研究 | けんきゅう | research |
| 子 | こ | child |
| 工場 | こうじょう | factory |
| 校長 | こうちょう | headmaster |
| 交通 | こうつう | traffic; transportation |
| 講堂 | こうどう | auditorium |
| 高等学校 | こうとうがっこう | high school |
| 公務員 | こうむいん | government worker |
| 心 | こころ | core; heart |
| ご存じ | ごぞんじ | knowing; acquaintance |
| こと | こと | thing; matter |
| 小鳥 | ことり | small bird |
| 細かい | こまかい | small; fine |
| 米 | こめ | uncooked rice |
| これから | これから | after this |
| コンサート | コンサート | concert |
| 今度 | こんど | now; next time |
| 今夜 | こんや | tonight |
| 最近 | さいきん | latest; nowadays |
| 最後 | さいご | last; end |
| 最初 | さいしょ | beginning; first |
| 下げる | さげる | to hang; to lower; to move back |
| さっき | さっき | some time ago |
| 騒ぐ | さわぐ | to make noise; to be excited |
| 触る | さわる | to touch |
| 産業 | さんぎょう | industry |
| 市 | し | city |
| 字 | じ | character |
| 仕方 | しかた | method |
| 時代 | じだい | era |
| 支度 | したく | to prepare |
| しっかり | しっかり | firmly; steadily |
| 辞典 | じてん | dictionary |
| じゃま | じゃま | hindrance; intrusion |
| 自由 | じゆう | freedom |
| 住所 | じゅうしょ | an address; a residence |
| 承知 | しょうち | to consent |
| 食事 | しょくじ | to have a meal |
| 女性 | じょせい | woman |
| 知らせる | しらせる | to notify |
| スーツ | スーツ | suit |
| 過ぎる | すぎる | to exceed |
| 凄い | すごい | terrific |
| 捨てる | すてる | to throw away |
| 砂 | すな | sand |
| 隅 | すみ | corner; nook |
| 済む | すむ | to finish |
| 西洋 | せいよう | western countries |
| 世話 | せわ | to look after |
| 線 | せん | line |
| 祖父 | そふ | grandfather |
| 祖母 | そぼ | grandmother |
| それで | それで | because of that |
| そろそろ | そろそろ | gradually; soon |
| 大学生 | だいがくせい | university student |
| 大事 | だいじ | important; valuable; serious matter |
| 大分 | だいぶ | greatly |
| 倒れる | たおれる | to break down |
| 確か | たしか | definite |
| 足す | たす | to add a number |
| 正しい | ただしい | correct |
| 建てる | たてる | to build |
| 立てる | たてる | to stand something up |
| 棚 | たな | shelves |
| 楽しみ | たのしみ | joy |
| 楽しむ | たのしむ | to enjoy oneself |
| 男性 | だんせい | male |
| チェックする | チェックする | to check |
| 力 | ちから | strength; power |
| ちっとも | ちっとも | not at all (used with a negative verb) |
| ちゃん | ちゃん | suffix for familiar female person |
| 付く | つく | to be attached |
| 続ける | つづける | to continue |
| 妻 | つま | (humble) wife |
| つもり | つもり | intention |
| 釣る | つる | to fish |
| 連れる | つれる | to lead |
| できるだけ | できるだけ | as much as possible |
| 手伝う | てつだう | to assist |
| 寺 | てら | temple |
| 電灯 | でんとう | electric light |
| 都 | と | metropolitan |
| 道具 | どうぐ | tool; means |
| 遠く | とおく | distant |
| 特別 | とくべつ | special |
| 途中 | とちゅう | on the way |
| 中々 | なかなか | considerably |
| 鳴る | なる | to sound |
| なるほど | なるほど | now I understand |
| におい | におい | a smell |
| 日記 | にっき | journal |
| 似る | にる | to be similar |
| 人形 | にんぎょう | doll; figure |
| 塗る | ぬる | to paint; to plaster |
| 寝坊 | ねぼう | sleeping in late |
| のど | のど | throat |
| 乗り物 | のりもの | vehicle |
| 葉 | は | leaf |
| 場合 | ばあい | situation |
| パート | パート | part time |
| 歯医者 | はいしゃ | dentist |
| 発音 | はつおん | pronunciation |
| はっきり | はっきり | clearly |
| 払う | はらう | to pay |
| 反対 | はんたい | opposition |
| 火 | ひ | fire |
| 日 | ひ | day; sun |
| ピアノ | ピアノ | piano |
| 光 | ひかり | light |
| 光る | ひかる | to shine; to glitter |
| 久しぶり | ひさしぶり | after a long time |
| 昼間 | ひるま | daytime; during the day |
| 昼休み | ひるやすみ | noon break |
| 深い | ふかい | deep |
| ぶどう | ぶどう | grapes |
| 太る | ふとる | to become fat |
| 不便 | ふべん | inconvenience |
| 降り出す | ふりだす | to start to rain |
| プレゼント | プレゼント | present |
| 別 | べつ | different |
| 変 | へん | strange |
| 星 | ほし | star |
| ほど | ほど | extent |
| 翻訳 | ほんやく | translation |
| または | または | or; otherwise |
| 周り | まわり | surroundings |
| 回る | まわる | to go around |
| 味噌 | みそ | bean paste |
| 皆 | みな | everybody |
| 港 | みなと | harbour |
| 向かう | むかう | to face |
| 昔 | むかし | olden days; former |
| 珍しい | めずらしい | rare |
| 申し上げる | もうしあげる | (humble) to say; to tell |
| もうすぐ | もうすぐ | soon |
| 戻る | もどる | to turn back |
| 役に立つ | やくにたつ | to be helpful |
| 焼ける | やける | to burn; to be roasted |
| やはり | やはり | as I thought; absolutely |
| 止む | やむ | to stop |
| 湯 | ゆ | hot water |
| 指 | ゆび | finger |
| 指輪 | ゆびわ | finger ring |
| 用 | よう | use |
| 理由 | りゆう | reason |
| 利用 | りよう | utilization |
| 両方 | りょうほう | both sides |
| 留守 | るす | absence |
| 別れる | わかれる | to separate |
| 沸く | わく | to boil; to grow hot; to get excited |
| 訳 | わけ | meaning; reason |

## N3: Kanji

**Không thấy (13):** 疑 候 殺 偶 偉 尻 幾 袖 謎 膝 僅 溺 籠

**Chỉ xuất hiện trong bài, chưa có bài Kanji (258):** 対 部 合 内 回 米 実 関 全 表 戦 現 調 約 首 性 的 要 成 期 和 機 平 加 数 初 指 支 点 活 原 共 得 解 交 予 向 際 勝 面 参 組 信 在 件 側 任 引 求 所 次 昨 官 投 示 打 直 両 式 確 果 容 必 演 歳 争 位 置 流 局 放 常 状 球 与 供 構 割 身 付 由 難 優 収 違 消 神 番 備 宅 害 配 警 訪 声 念 例 然 追 葉 働 形 景 落 好 頭 負 失 差 末 若 種 美 命 福 望 非 観 横 深 申 様 財 呼 良 満 敗 値 突 光 積 他 処 太 否 師 登 速 存 飛 号 単 座 破 責 捕 給 苦 迎 園 具 辞 因 馬 富 彼 未 舞 亡 冷 適 寄 込 顔 類 王 返 背 熱 険 頼 船 途 抜 留 罪 努 精 散 静 浮 絶 幸 押 倒 等 老 曲 徒 勤 遅 居 雑 招 欠 更 刻 抱 犯 恐 息 戻 願 絵 越 欲 互 束 似 列 探 逃 遊 夢 君 緒 折 暮 酒 掛 到 寝 盗 吸 陽 御 歯 吹 娘 誤 畑 慣 昔 貧 泳 祖 杯 皆 鳴 腹 煙 頂 箱 晩 髪 忙 粧 靴 恥 猫 脇 鍋 頃 挨 餌 諦 戚 拶

## N3: Từ không thấy (327)

| Từ | Cách đọc | Nghĩa (tiếng Anh, theo nguồn) |
|---|---|---|
| アイスクリーム | アイスクリーム | ice cream |
| アイロン | アイロン | (electric) iron |
| 握手 | あくしゅ | handshake |
| 悪魔 | あくま | devil; demon; evil spirit |
| 扱う | あつかう | to handle; to deal with; to treat |
| あと | あと | trace; tracks; remains; ruins; scar; mark; sign |
| あらゆる | あらゆる | all; every |
| 或 | ある | a certain...; some... |
| アルバム | アルバム | album |
| 泡 | あわ | bubble; foam; froth; head on beer |
| 勢い | いきおい | force; vigor; energy; spirit |
| 生き物 | いきもの | living thing; animal |
| 意志 | いし | will; volition |
| いずれ | いずれ | where; which; who |
| いたずら | いたずら | tease; prank; trick; practical joke |
| 位置 | いち | place; situation; position; location |
| 一瞬 | いっしゅん | a moment; an instant |
| 一体 | いったい | one object; one body; what on earth?; really?; generally |
| 稲 | いね | rice-plant |
| 居間 | いま | living room (western style) |
| 岩 | いわ | rock; crag |
| 言わば | いわば | so to speak |
| いわゆる | いわゆる | the so-called; so to speak |
| インク | インク | ink |
| 引退 | いんたい | retire |
| ウイスキー | ウイスキー | whisky |
| 訴える | うったえる | to sue (a person); to resort to; to appeal to |
| 奪う | うばう | to snatch away |
| 裏切る | うらぎる | to betray; to turn traitor to; to double-cross |
| 援助 | えんじょ | assistance; aid; support |
| 老い | おい | old age; old person; the old; the aged |
| 王様 | おうさま | king |
| 覆う | おおう | to cover; to hide; to conceal; to wrap; to disguise |
| オーバー | オーバー | overcoat; over |
| 丘 | おか | hill; height; knoll; rising ground |
| 幼い | おさない | very young; childish |
| おそらく | おそらく | perhaps |
| 恐ろしい | おそろしい | terrible; dreadful |
| 穏やか | おだやか | calm; gentle; quiet |
| 劣る | おとる | to fall behind; to be inferior to |
| 溺れる | おぼれる | to be drowned; to indulge in |
| おまえ | おまえ | (familiar) you (sing); presence (of a high personage) |
| 思わず | おもわず | unintentional; spontaneous |
| 及ぼす | およぼす | to exert; to cause; to exercise |
| 会合 | かいごう | meeting; assembly |
| 外交 | がいこう | diplomacy |
| 解釈 | かいしゃく | explanation; interpretation |
| 香り | かおり | aroma; fragrance; scent; smell |
| 輝く | かがやく | to shine; to glitter; to sparkle |
| 覚悟 | かくご | resolution; resignation; readiness; preparedness |
| 拡大 | かくだい | magnification; enlargement |
| 学問 | がくもん | scholarship; study; learning |
| 陰 | かげ | shade; shadow; other side |
| 加減 | かげん | addition and subtraction; allowance for |
| 籠 | かご | basket; cage |
| 家事 | かじ | housework; domestic chores |
| 賢い | かしこい | wise; clever; smart |
| 方々 | かたがた | persons; this and that; here and there; everywhere |
| 活気 | かっき | energy; liveliness |
| 髪の毛 | かみのけ | hair (head) |
| 科目 | かもく | (school) subject; curriculum; course |
| かわいそう | かわいそう | poor; pitiable; pathetic |
| 勘 | かん | perception; intuition; the sixth sense |
| 観察 | かんさつ | observation; survey |
| 患者 | かんじゃ | a patient |
| 関連 | かんれん | relation; connection; relevance |
| 議会 | ぎかい | Diet; congress; parliament |
| 技師 | ぎし | engineer; technician |
| きつい | きつい | tight; close; intense |
| 気付く | きづく | to notice; to recognize; to become aware of |
| 気の毒 | きのどく | pitiful; a pity |
| 寄付 | きふ | contribution; donation |
| 奇妙 | きみょう | strange; queer; curious |
| 疑問 | ぎもん | question; problem; doubt; guess |
| 巨大 | きょだい | huge; gigantic; enormous |
| 金銭 | きんせん | money; cash |
| 金属 | きんぞく | metal |
| 金融 | きんゆう | monetary circulation; credit situation |
| 偶然 | ぐうぜん | (by) chance; unexpectedly; suddenly |
| 癖 | くせ | a habit (often a bad habit); peculiarity |
| グランド | グランド | gland; grand; (electrical) ground |
| 狂う | くるう | to go mad; to get out of order |
| 暮れ | くれ | year end; sunset; nightfall; end |
| 軍隊 | ぐんたい | army; troops |
| 敬意 | けいい | respect; honour |
| 警告 | けいこく | warning; advice |
| 経由 | けいゆ | go by the way; via |
| 欠陥 | けっかん | defect; fault; deficiency |
| 結局 | けっきょく | after all; eventually |
| 見解 | けんかい | opinion; point of view |
| 現実 | げんじつ | reality |
| 建設 | けんせつ | construction; establishment |
| 建築 | けんちく | construction; architecture |
| 攻撃 | こうげき | attack; strike; offensive; criticism; censure |
| 交際 | こうさい | company; friendship; association; society; acquaintance |
| 強盗 | ごうとう | robbery; burglary |
| 幸福 | こうふく | happiness; blessedness |
| 克服 | こくふく | subjugation; conquest |
| 穀物 | こくもつ | grain; cereal; corn |
| 国家 | こっか | state; country; nation |
| 国会 | こっかい | National Diet; parliament; congress |
| 諺 | ことわざ | proverb; maxim |
| こんなに | こんなに | so; like this; in this way |
| 婚約 | こんやく | engagement; betrothal |
| 混乱 | こんらん | disorder; chaos; confusion; mayhem |
| 幸い | さいわい | happiness; blessedness |
| 作物 | さくもつ | produce (e.g. agricultural); crops |
| 作曲 | さっきょく | composition; setting (of music) |
| ざっと | ざっと | roughly; in round numbers |
| さて | さて | well; now; then |
| 差別 | さべつ | discrimination; distinction; differentiation |
| 作法 | さほう | manners; etiquette; propriety |
| 騒ぎ | さわぎ | uproar; disturbance |
| 酸素 | さんそ | oxygen |
| 詩 | し | poem; verse of poetry |
| ジーンズ | ジーンズ | jeans |
| ジェット機 | ジェットき | jet aeroplane |
| しかも | しかも | moreover; furthermore; nevertheless; and yet |
| しきりに | しきりに | frequently; repeatedly; incessantly; eagerly |
| 刺激 | しげき | stimulus; impetus; incentive |
| 自殺 | じさつ | suicide |
| 事情 | じじょう | circumstances; consideration; conditions; situation; reasons |
| 詩人 | しじん | poet |
| 沈む | しずむ | to sink; to feel depressed |
| 事態 | じたい | situation; present state of affairs |
| 失業 | しつぎょう | unemployment |
| 失望 | しつぼう | disappointment; despair |
| 芝居 | しばい | play; drama |
| しばしば | しばしば | often; again and again; frequently |
| 霜 | しも | frost |
| 重大 | じゅうだい | serious; important; grave; weighty |
| 主義 | しゅぎ | doctrine; rule; principle |
| 手段 | しゅだん | means; way; measure |
| 出身 | しゅっしん | graduate from; come from |
| 主要 | しゅよう | chief; main; principal; major |
| 上等 | じょうとう | superiority; first class; very good |
| 商売 | しょうばい | trade; business; commerce; transaction; occupation |
| 女王 | じょおう | queen |
| 食物 | しょくもつ | food; foodstuff |
| 食欲 | しょくよく | appetite (for food) |
| 書斎 | しょさい | study |
| 署名 | しょめい | signature |
| 書物 | しょもつ | books |
| 女優 | じょゆう | actress |
| 尻 | しり | buttocks; bottom |
| 神経 | しんけい | nerve; sensitivity |
| 真剣 | しんけん | seriousness; earnestness |
| 信仰 | しんこう | (religious) faith; belief; creed |
| 人種 | じんしゅ | race (of people) |
| 身体 | しんたい | the body |
| 審判 | しんぱん | refereeing; trial; judgement; umpire; referee |
| 人物 | じんぶつ | character; personality; person; man; personage; talented man |
| 人類 | じんるい | mankind; humanity |
| 巣 | す | nest; rookery; breeding place; beehive; cobweb |
| 水準 | すいじゅん | water level; level; standard |
| スケート | スケート | skate(s); skating |
| すなわち | すなわち | that is; namely (i.e.) |
| 鋭い | するどい | pointed; sharp |
| せい | せい | cause; reason; fault |
| 精々 | せいぜい | at the most; at best; to the utmost; as much (far) as possible |
| 生物 | せいぶつ | living thing; organism; creature; life |
| 生命 | せいめい | life; existence |
| 石炭 | せきたん | coal |
| 世間 | せけん | world; society |
| 設計 | せっけい | plan; design |
| 絶滅 | ぜつめつ | destruction; extinction |
| 先日 | せんじつ | the other day; a few days ago |
| 相続 | そうぞく | succession; inheritance |
| 相当 | そうとう | suitable; fair; tolerable; proper |
| 組織 | そしき | organization; structure; construction; tissue; system |
| そっと | そっと | softly; gently; quietly; secretly |
| 袖 | そで | sleeve |
| そのうち | そのうち | eventually; sooner or later; of the previously mentioned |
| それでも | それでも | but (still); and yet; nevertheless; even so; notwithstanding |
| 損害 | そんがい | damage; injury; loss |
| 大統領 | だいとうりょう | president; chief executive |
| 大半 | たいはん | majority; mostly; generally |
| 大部分 | だいぶぶん | most part; greater part; majority |
| タイプライター | タイプライター | typewriter |
| 大陸 | たいりく | continent |
| 叩く | たたく | to strike; to clap; to dust; to beat |
| 直ちに | ただちに | at once; immediately; directly; in person |
| 谷 | たに | valley |
| 偶 | たま | occasional; rare; infrequent |
| 地位 | ちい | (social) position; status |
| チーズ | チーズ | cheese |
| 地区 | ちく | district; section; sector |
| 知事 | ちじ | prefectural governor |
| 地平線 | ちへいせん | horizon |
| 著者 | ちょしゃ | author; writer |
| 塵 | ちり | dust; dirt |
| 通過 | つうか | passage through; passing |
| 翼 | つばさ | wings |
| 積もる | つもる | to pile up |
| 抵抗 | ていこう | electrical resistance; resistance; opposition |
| 適する | てきする | to fit; to suit |
| できれば | できれば | if possible |
| 手品 | てじな | sleight of hand; conjuring trick; magic; juggling |
| 哲学 | てつがく | philosophy |
| 鉄道 | てつどう | railroad |
| 典型 | てんけい | type; pattern; archetypal |
| 天候 | てんこう | weather |
| 党 | とう | party (political) |
| 塔 | とう | tower; pagoda |
| 同一 | どういつ | identity; sameness; similarity |
| 道徳 | どうとく | morals |
| 同様 | どうよう | identical; equal to; same (kind); like |
| 通り過ぎる | とおりすぎる | to pass; to pass through |
| 毒 | どく | poison; toxicant |
| 独立 | どくりつ | independence (e.g. Ind. Day); self-support |
| 年月 | としつき | months and years |
| 突然 | とつぜん | abruptly; suddenly; unexpectedly; all at once |
| とにかく | とにかく | anyhow; at any rate; anyway; somehow or other; generally speaking; in any case |
| 飛ばす | とばす | to skip over; to omit |
| 飛び出す | とびだす | to jump out; to rush out; to fly out |
| ドライブ | ドライブ | drive; trip by car; driving |
| トランプ | トランプ | playing cards (lit: trump) |
| 取り上げる | とりあげる | to take up; to pick up; to disqualify; to confiscate; to deprive |
| なお | なお | still; yet |
| 無し | なし | without |
| 謎 | なぞ | riddle; puzzle; enigma |
| 納得 | なっとく | consent; assent; understanding |
| 怠ける | なまける | to be idle; to neglect |
| 握る | にぎる | to grasp; to seize; to mould sushi |
| 日光 | にっこう | sunlight |
| にっこり | にっこり | smile sweetly; smile; grin |
| 抜ける | ぬける | to come out; to fall out; to be omitted |
| 鼠 | ねずみ | mouse; rat; dark gray; slate color |
| 熱帯 | ねったい | tropics |
| 年代 | ねんだい | age; era; period; date |
| 農民 | のうみん | farmers; peasants |
| 軒 | のき | eaves |
| 望み | のぞみ | wish; desire; (a) hope |
| ノック | ノック | knock; fungo (baseball) |
| バイオリン | バイオリン | violin |
| 馬鹿 | ばか | fool; idiot; trivial matter; folly |
| 博士 | はかせ | doctorate; PhD |
| 莫大 | ばくだい | enormous; vast |
| 爆発 | ばくはつ | explosion; detonation; eruption |
| 旗 | はた | flag |
| 裸 | はだか | naked; nude |
| 罰する | ばっする | to punish; to penalize |
| ばったり | ばったり | with a clash (thud); with a bang; plump; flop |
| 反抗 | はんこう | opposition; resistance |
| 犯人 | はんにん | offender; criminal |
| ピクニック | ピクニック | picnic |
| 膝 | ひざ | knee; lap |
| 美人 | びじん | beautiful person (woman) |
| ビデオ | ビデオ | video |
| 人込み | ひとごみ | crowd of people |
| 等しい | ひとしい | equal |
| 批評 | ひひょう | criticism; review; commentary |
| 紐 | ひも | string; cord; pimp |
| 平等 | びょうどう | equality (a); impartiality; evenness |
| 表面 | ひょうめん | surface; outside; face; appearance |
| 笛 | ふえ | flute; pipe |
| 武器 | ぶき | weapon; arms; ordinance |
| 不幸 | ふこう | unhappiness; sorrow; misfortune; disaster; accident; death |
| 不自由 | ふじゆう | discomfort; disability; inconvenience; destitution |
| 夫人 | ふじん | wife; Mrs; madam |
| 婦人 | ふじん | woman; female |
| 双子 | ふたご | twins; a twin |
| 再び | ふたたび | again; once more; a second time |
| 縁 | ふち | rim; brim; edge; brink |
| 物理 | ぶつり | physics |
| ふと | ふと | suddenly; casually; accidentally; incidentally; unexpectedly; unintentionally |
| 不平 | ふへい | complaint; discontent; dissatisfaction |
| 不利 | ふり | disadvantage; handicap; unfavorable; drawback |
| 震える | ふるえる | to shiver; to shake; to quake |
| ブレーキ | ブレーキ | a brake |
| 触れる | ふれる | to touch; to be touched; to touch on a subject; to feel; to violate (law, copyright, etc.); to perceive |
| 文明 | ぶんめい | civilization; culture |
| 塀 | へい | wall; fence |
| 冒険 | ぼうけん | risk; venture; adventure |
| 豊富 | ほうふ | abundance; wealth; plenty; bounty |
| 吠える | ほえる | to bark; to bay; to howl; to bellow; to roar; to cry |
| ボーイ | ボーイ | boy |
| ボート | ボート | rowing boat |
| 仏 | ほとけ | Buddha; merciful person; Buddhist image; the dead |
| 頬 | ほほ | cheek (of face) |
| 微笑む | ほほえむ | to smile |
| 濠 | ほり | moat |
| マーケット | マーケット | market |
| まさか | まさか | by no means |
| 松 | まつ | pine tree; highest (of a three-tier ranking system) |
| 万一 | まんいち | by some chance; by some possibility; if by any chance |
| 満ちる | みちる | to be full; to rise (tide); to mature; to expire |
| 明後日 | みょうごにち | day after tomorrow |
| 虫歯 | むしば | cavity; tooth decay; decayed tooth; caries |
| 芽 | め | sprout |
| 明確 | めいかく | clear up; clarify; define |
| 命じる | めいじる | to order; to command; to appoint |
| 綿 | めん | cotton; padding |
| 毛布 | もうふ | blanket |
| 持ち上げる | もちあげる | to raise; to lift up; to flatter |
| 物音 | ものおと | sounds |
| 物事 | ものごと | things; everything |
| 模様 | もよう | pattern; figure; design |
| やがて | やがて | before long; soon; at length |
| 厄介 | やっかい | trouble; burden; care; bother |
| 雇う | やとう | to employ; to hire |
| やや | やや | a little; partially; somewhat; a short time; a while |
| 有能 | ゆうのう | able; capable; efficient; skill |
| ユーモア | ユーモア | humor |
| 愉快 | ゆかい | pleasant; happy |
| 夜明け | よあけ | dawn; daybreak |
| 要求 | ようきゅう | request; demand; requisition |
| 用心 | ようじん | care; precaution; guarding; caution |
| 要するに | ようするに | in a word; after all; the point is ..; in short .. |
| 要点 | ようてん | gist; main point |
| 予期 | よき | expectation; assume will happen; forecast |
| 横切る | よこぎる | to cross (e.g. arms); to traverse |
| 予測 | よそく | prediction; estimation |
| ヨット | ヨット | yacht |
| 世の中 | よのなか | society; the world; the times |
| 余分 | よぶん | extra; excess; surplus |
| ライター | ライター | lighter; rider; writer |
| ラケット | ラケット | paddle; racket |
| 陸 | りく | six (used in legal documents) |
| 連続 | れんぞく | serial; consecutive; continuity; continuing |
| 老人 | ろうじん | the aged; old person |
| ロケット | ロケット | locket; rocket |
| 論じる | ろんじる | to argue; to discuss; to debate |
| 論争 | ろんそう | controversy; dispute |
| わざと | わざと | on purpose |
| 我々 | われわれ | we |
| 湾 | わん | bay; gulf; inlet |

## N3: Từ ngắn cần soát tay (17)

| Từ | Cách đọc | Nghĩa (tiếng Anh, theo nguồn) |
|---|---|---|
| あっ | あっ | Ah!; Oh! |
| カー | カー | car |
| けち | けち | stinginess; miser; miserliness |
| だが | だが | but; however; (and) yet; nevertheless |
| で | で | outflow; coming (going) out; graduate (of) |
| デモ | デモ | (abbreviation) demo; demonstration |
| トン | トン | ton |
| ノー | ノー | no |
| はあ | はあ | yes; indeed; well |
| バン | バン | bun; van (caravan); VAN (value-added network) |
| ピン | ピン | pin |
| プロ | プロ | professional |
| ほぼ | ほぼ | almost; roughly; approximately |
| まあ | まあ | (female) you might say |
| ママ | ママ | Mama |
| ミス | ミス | miss (mistake, error, failure); Miss |
| メモ | メモ | memorandum |

## N3: Từ chỉ xuất hiện trong bài (955)

| Từ | Cách đọc | Nghĩa (tiếng Anh, theo nguồn) |
|---|---|---|
| 愛 | あい | love |
| 愛情 | あいじょう | love; affection |
| 合図 | あいず | sign; signal |
| 愛する | あいする | to love |
| 相手 | あいて | companion; partner; company |
| あいにく | あいにく | unfortunately; Sorry; but.... |
| アウト | アウト | out |
| 明かり | あかり | lamplight; light (in general); brightness |
| 空き | あき | room; time to spare; emptiness |
| 飽きる | あきる | to get tired of; to lose interest in; to have enough |
| 与える | あたえる | to give; to present; to award |
| 辺り | あたり | vicinity; nearby |
| 当たる | あたる | to be hit; to be successful; to be equivalent to |
| あちこち | あちこち | here and there |
| 集まり | あつまり | gathering; meeting; assembly; collection |
| 当てる | あてる | to hit; to apply a patch |
| 穴 | あな | hole |
| 油 | あぶら | oil |
| 誤り | あやまり | error |
| 粗 | あら | defect; flaw; blemish; weak point |
| 嵐 | あらし | storm; tempest |
| 新た | あらた | new; fresh; novel |
| 現す | あらわす | to show; to indicate; to display |
| 表す | あらわす | to express; to show; to reveal |
| 現れ | あらわれ | embodiment; materialization |
| 現れる | あらわれる | to appear; to come in sight; to become visible; to express oneself |
| あるいは | あるいは | or; possibly |
| 合わせる | あわせる | to join together; to be opposite; to face; to unite |
| 哀れ | あわれ | helpless; pity; sorrow; grief |
| 案 | あん | plan; suffix meaning draft |
| 暗記 | あんき | memorization; learning by heart |
| 安定 | あんてい | stability; equilibrium |
| あんなに | あんなに | to that extent; to that degree |
| あんまり | あんまり | not very; not much; remainder; rest |
| 委員 | いいん | committee member |
| 行き | いき | going |
| 息 | いき | breath; tone |
| いけない | いけない | must not do; bad; wrong; not good |
| 意思 | いし | intention; purpose |
| 医師 | いし | doctor; physician |
| 維持 | いじ | maintenance; preservation |
| 意識 | いしき | consciousness; senses |
| 異常 | いじょう | strangeness; abnormality; disorder |
| 泉 | いずみ | spring; fountain |
| 板 | いた | board; plank |
| 偉大 | いだい | greatness |
| 抱く | いだく | (slang) to embrace; to hug; to harbour; to entertain |
| 痛み | いたみ | pain; ache; sore; grief; distress |
| 至る | いたる | to come; to arrive |
| いち | いち | market; fair |
| 一度に | いちどに | all at once |
| 一家 | いっか | a house; a home; a family; a household |
| 一種 | いっしゅ | a species; a kind; a variety |
| 一生 | いっしょう | whole life; a lifetime; all through life |
| 一層 | いっそう | much more; still more; all the more |
| 一致 | いっち | coincidence; agreement; conformity |
| いつでも | いつでも | (at) any time; always; at all times; never (neg) |
| 一方 | いっぽう | on the other hand; meanwhile; only; simple; in turn |
| いつまでも | いつまでも | forever; for good; eternally; as long as one likes; indefinitely |
| 移動 | いどう | removal; migration; movement |
| 居眠り | いねむり | dozing; nodding off |
| 命 | いのち | command; decree; life; destiny |
| 衣服 | いふく | clothes |
| 今に | いまに | before long; even now |
| 今にも | いまにも | at any time; soon |
| 否 | いや | no; the noes |
| 以来 | いらい | since; henceforth |
| 依頼 | いらい | request; commission; dispatch; dependence; trust |
| いらっしゃい | いらっしゃい | welcome |
| 医療 | いりょう | medical care; medical treatment |
| 祝い | いわい | celebration; festival |
| 祝う | いわう | to congratulate; to celebrate |
| うがい | うがい | gargle; rinse mouth |
| 受け取る | うけとる | to receive; to get; to accept; to take |
| 動かす | うごかす | to move; to shift |
| 失う | うしなう | to lose; to part with |
| 疑う | うたがう | to doubt; to distrust; to be suspicious of; to suspect |
| 宇宙 | うちゅう | universe; cosmos; space |
| 撃つ | うつ | to attack; to defeat; to destroy |
| 移す | うつす | to remove; to transfer; to infect |
| うなる | うなる | to groan; to moan |
| 生まれ | うまれ | birth; birth-place |
| 梅 | うめ | plum; plum-tree; lowest (of a three-tier ranking system) |
| 売れる | うれる | to be sold |
| 噂 | うわさ | rumour; report; gossip; common talk |
| 運 | うん | fortune; luck |
| 柄 | え | handle; grip |
| 永久 | えいきゅう | eternity; perpetuity; immortality |
| 営業 | えいぎょう | business; trade; management |
| 衛星 | えいせい | satellite |
| 描く | えがく | to draw; to paint; to sketch; to depict; to describe |
| エネルギー | エネルギー | energy (de: Energie) |
| 得る | える | to get; to gain; to win |
| 演技 | えんぎ | acting; performance |
| エンジン | エンジン | engine |
| 演説 | えんぜつ | speech; address |
| 御 | お | honourable |
| 王 | おう | king; ruler; sovereign; monarch |
| 追う | おう | to chase; to run after |
| 王子 | おうじ | prince |
| 応じる | おうじる | to respond; to satisfy; to accept; to comply with; to apply for |
| 横断 | おうだん | crossing |
| 終える | おえる | to finish |
| 沖 | おき | open sea |
| 奥 | おく | interior; inner part |
| 収める | おさめる | to obtain; to reap; to pay; to supply; to accept |
| おしゃべり | おしゃべり | chattering; talk; idle talk |
| 恐れる | おそれる | to fear; to be afraid of |
| お互い | おたがい | mutual; reciprocal; each other |
| 鬼 | おに | ogre; demon; it (i.e., in a game of tag) |
| 帯 | おび | band (e.g. conduction, valence) |
| お昼 | おひる | lunch; noon |
| オフィス | オフィス | office |
| おめでとう | おめでとう | Congratulations!; an auspicious occasion! |
| 主に | おもに | mainly; primarily |
| 泳ぎ | およぎ | swimming |
| およそ | およそ | about; roughly; as a rule; approximately |
| 居る | おる | to be (animate); to be; to exist |
| 恩 | おん | favour; obligation; debt of gratitude |
| 音 | おん | sound; note |
| 温暖 | おんだん | warmth |
| 温度 | おんど | temperature |
| 可 | か | passable |
| 課 | か | counter for chapters (of a book) |
| 会 | かい | meeting; assembly; party; association; club |
| 害 | がい | injury; harm; evil influence; damage |
| 会員 | かいいん | member; the membership |
| 絵画 | かいが | picture |
| 開始 | かいし | start; commencement; beginning |
| 外出 | がいしゅつ | outing; going out |
| 快適 | かいてき | pleasant; agreeable; comfortable |
| 回復 | かいふく | recovery (from illness); improvement; rehabilitation; restoration |
| 画家 | がか | painter; artist |
| 抱える | かかえる | to hold or carry under or in the arms |
| 価格 | かかく | price; value; cost |
| 係 | かかり | official; duty; person in charge |
| 限る | かぎる | to restrict; to limit; to confine |
| 学 | がく | learning; scholarship; erudition; knowledge |
| 額 | がく | (picture) frame; framed picture |
| 学者 | がくしゃ | scholar |
| 学習 | がくしゅう | study; learning |
| 隠す | かくす | to hide; to conceal |
| 隠れる | かくれる | to hide; to be hidden; to conceal oneself; to disappear |
| 影 | かげ | shade; shadow; other side |
| 過去 | かこ | the past; bygone days; the previous |
| 囲む | かこむ | to surround; to encircle |
| 火災 | かさい | conflagration; fire |
| 菓子 | かし | pastry |
| 貸し | かし | loan; lending |
| 歌手 | かしゅ | singer |
| 数 | かず | number; figure |
| 型 | かた | mold; model; style; shape; data-type |
| 肩 | かた | shoulder |
| 硬い | かたい | solid; hard (esp. metal, stone); unpolished writing |
| 刀 | かたな | sword; saber; knife; engraving tool |
| 語る | かたる | to talk; to tell; to recite |
| 価値 | かち | value; worth; merit |
| 勝ち | かち | win; victory |
| 活動 | かつどう | action; activity |
| 活用 | かつよう | conjugation; practical use |
| 悲しむ | かなしむ | to be sad; to mourn for; to regret |
| 必ずしも | かならずしも | (not) always; (not) necessarily; (not) all; (not) entirely |
| 金 | かね | money |
| 金持ち | かねもち | rich man |
| 株 | かぶ | share; stock; stump (of tree) |
| 神 | かみ | god |
| かもしれない | かもしれない | may; might; perhaps; may be; possibly |
| 河 | かわ | river; stream |
| 革 | かわ | leather |
| 皮 | かわ | skin; hide; leather; fur; pelt; bark; shell |
| かわいらしい | かわいらしい | lovely; sweet |
| 缶 | かん | can; tin |
| 考え | かんがえ | thinking; thought; ideas; intention |
| 感覚 | かんかく | sense; sensation |
| 環境 | かんきょう | environment; circumstance |
| 歓迎 | かんげい | welcome; reception |
| 感じ | かんじ | feeling; sense; impression |
| 勘定 | かんじょう | calculation; counting; consideration |
| 感情 | かんじょう | emotion(s); feeling(s); sentiment |
| 感じる | かんじる | to feel; to sense; to experience |
| 感心 | かんしん | admiration; Well done! |
| 関心 | かんしん | concern; interest |
| 関する | かんする | to concern; to be related |
| 完全 | かんぜん | perfection; completeness |
| 管理 | かんり | control; management (e.g. of a business) |
| 完了 | かんりょう | completion; conclusion |
| 議員 | ぎいん | member of the Diet; congress or parliament |
| 機械 | きかい | machine; mechanism |
| 効く | きく | to be effective |
| 気候 | きこう | climate |
| 岸 | きし | bank; coast; shore |
| 生地 | きじ | cloth; fabric; material; texture |
| 傷 | きず | wound; injury; hurt; cut |
| 帰宅 | きたく | returning home |
| 貴重 | きちょう | precious; valuable |
| 議長 | ぎちょう | chairman |
| きちんと | きちんと | precisely; accurately |
| 気に入る | きにいる | to be pleased with; to suit |
| 記入 | きにゅう | entry; filling in of forms |
| 希望 | きぼう | hope; wish; aspiration |
| 基本 | きほん | foundation; basis; standard |
| 決まり | きまり | settlement; conclusion; regulation; rule |
| 気味 | きみ | sensation; feeling |
| 逆 | ぎゃく | reverse; opposite |
| キャンプ | キャンプ | camp |
| 休暇 | きゅうか | holiday; day off; furlough |
| 休憩 | きゅうけい | rest; break; recess; intermission |
| 吸収 | きゅうしゅう | absorption; suction; attraction |
| 救助 | きゅうじょ | relief; aid; rescue |
| 急速 | きゅうそく | rapid (e.g. progress) |
| 行儀 | ぎょうぎ | manners |
| 教師 | きょうし | teacher (classroom) |
| 教授 | きょうじゅ | teaching; instruction; professor |
| 強調 | きょうちょう | emphasis; stress; stressed point |
| 共通 | きょうつう | commonness; community |
| 共同 | きょうどう | cooperation; association; collaboration; joint |
| 許可 | きょか | permission; approval |
| 局 | きょく | bureau; department |
| 嫌う | きらう | to hate; to dislike; to loathe |
| 切れ | きれ | cloth; piece; cut; chop |
| 議論 | ぎろん | argument; discussion; dispute |
| 銀 | ぎん | silver; silver coin; silver paint |
| 禁煙 | きんえん | No Smoking! |
| 金額 | きんがく | amount of money |
| 金庫 | きんこ | safe; vault; treasury; provider of funds |
| 禁止 | きんし | prohibition; ban |
| 近代 | きんだい | present day |
| 筋肉 | きんにく | muscle; sinew |
| 金曜 | きんよう | (abbreviation) Friday |
| 句 | く | sentence |
| 食う | くう | (male) (vulgar) to eat |
| 臭い | くさい | odour; scent; smell; stench |
| 鎖 | くさり | chain |
| 管 | くだ | pipe; tube |
| 具体 | ぐたい | concrete; tangible; material |
| 下す | くだす | to lower; to let go down |
| 下り | くだり | down-train (going away from Tokyo) |
| 苦痛 | くつう | pain; agony |
| 区別 | くべつ | distinction; differentiation; classification |
| 組 | くみ | class; group; team; set |
| 組合 | くみあい | association; union |
| 組む | くむ | to put together |
| 位 | くらい | grade; rank; about |
| 暮らし | くらし | living; livelihood; subsistence; circumstances |
| クラシック | クラシック | classic(s) |
| 暮らす | くらす | to live; to get along |
| グラス | グラス | glass; grass |
| クリーム | クリーム | cream |
| 繰り返す | くりかえす | to repeat; to do something over again |
| グループ | グループ | group |
| 苦しむ | くるしむ | to suffer; to groan; to be worried |
| 苦労 | くろう | troubles; hardships |
| 加える | くわえる | to append; to sum up; to add (up) |
| 加わる | くわわる | to join in; to accede to; to increase; to gain in (influence) |
| 訓 | くん | native Japanese reading of a Chinese character |
| 軍 | ぐん | army; force; troops |
| 訓練 | くんれん | practice; training |
| 計 | けい | plan |
| 経営 | けいえい | management; administration |
| 傾向 | けいこう | tendency; trend; inclination |
| 計算 | けいさん | calculation; reckoning |
| 刑事 | けいじ | criminal case; (police) detective |
| 掲示 | けいじ | notice; bulletin |
| 芸術 | げいじゅつ | (fine) art; the arts |
| ケース | ケース | case |
| 怪我 | けが | injury (to animate object); hurt |
| 劇 | げき | drama; play |
| 化粧 | けしょう | make-up (cosmetic) |
| 決心 | けっしん | determination; resolution |
| 決定 | けってい | decision; determination |
| 欠点 | けってん | faults; defect; weakness |
| 月曜 | げつよう | Monday |
| 結論 | けつろん | conclusion |
| 煙 | けむり | smoke; fumes |
| 券 | けん | ticket; coupon; bond; certificate |
| 県 | けん | prefecture |
| 限界 | げんかい | limit; bound |
| 言語 | げんご | language |
| 検査 | けんさ | inspection (e.g. customs, factory); examination |
| 現状 | げんじょう | present condition; existing state; status quo |
| 現代 | げんだい | nowadays; modern times; present-day |
| 現場 | げんば | actual spot; scene; scene of the crime |
| 憲法 | けんぽう | constitution |
| 恋 | こい | love; tender passion |
| 恋人 | こいびと | lover; sweetheart |
| 幸運 | こううん | good luck; fortune |
| 豪華 | ごうか | wonderful; gorgeous; splendor; pomp; extravagance |
| 航空 | こうくう | aviation; flying |
| 光景 | こうけい | scene; spectacle |
| 合計 | ごうけい | sum total; total amount |
| 後者 | こうしゃ | the latter |
| 構成 | こうせい | organization; composition |
| 高速 | こうそく | high speed; high gear |
| 行動 | こうどう | action; conduct; behaviour; mobilization |
| 工場 | こうば | factory; plant; mill; workshop |
| 公平 | こうへい | fairness; impartial; justice |
| 候補 | こうほ | candidacy |
| 考慮 | こうりょ | consideration; taking into account |
| 越える | こえる | to exceed; to cross over; to cross |
| コーチ | コーチ | coach |
| コード | コード | code; cord; chord |
| 凍る | こおる | to freeze; to be frozen over; to congeal |
| ゴール | ゴール | goal |
| 語学 | ごがく | language study |
| 呼吸 | こきゅう | breath; respiration |
| 故郷 | こきょう | home town; birthplace; old village; historic village |
| 極 | ごく | quite; very |
| 国語 | こくご | national language |
| 国民 | こくみん | national; people; citizen |
| 腰 | こし | hip |
| 個人 | こじん | individual; private person; personal; private |
| 越す | こす | to go over (e.g. with audience) |
| 国境 | こっきょう | national or state border |
| 異なる | ことなる | to differ; to vary; to disagree |
| 粉 | こな | flour; meal; powder |
| 好み | このみ | liking; taste; choice |
| 好む | このむ | to like; to prefer |
| コピー | コピー | a (photo)copy; blurb on a book jacket |
| 小麦 | こむぎ | wheat |
| 小屋 | こや | hut; cabin; shed; (animal) pen |
| これら | これら | these |
| 頃 | ころ | time; about; toward; approximately (time) |
| 殺す | ころす | to kill |
| 今回 | こんかい | now; this time; lately |
| 困難 | こんなん | difficulty; distress |
| コンピューター | コンピューター | computer |
| 差 | さ | difference; variation |
| サービス | サービス | service; support system; goods or services without charge |
| 際 | さい | on the occasion of; circumstances |
| 最高 | さいこう | highest; supreme; the most |
| 財産 | ざいさん | property; fortune; assets |
| 最中 | さいちゅう | in the middle of |
| 最低 | さいてい | least; lowest; worst |
| 才能 | さいのう | talent; ability |
| 境 | さかい | border; boundary; mental state |
| 逆らう | さからう | to go against; to oppose; to disobey; to defy |
| 盛り | さかり | height (e.g. of summer); peak (e.g. of cherry blossom season); (in) season; full bloom |
| 作業 | さぎょう | work; operation; manufacturing; fatigue duty |
| 昨 | さく | last (year); yesterday |
| 作品 | さくひん | work; opus; performance; production |
| 酒 | さけ | alcohol; sake |
| 叫ぶ | さけぶ | to shout; to cry |
| 避ける | さける | to avoid (physical contact ); to ward off; to avert |
| 支える | ささえる | to be blocked; to choke; to be obstructed |
| 指す | さす | to point; to put up umbrella; to play |
| 座席 | ざせき | seat |
| 札 | さつ | banknote; bill; note; paper money |
| 作家 | さっか | author; writer; novelist; artist |
| さっぱり | さっぱり | feeling refreshed; feeling relieved; neat; trimmed |
| 砂漠 | さばく | desert |
| 様々 | さまざま | varied; various |
| 覚ます | さます | to awaken |
| 覚める | さめる | to wake; to wake up |
| 左右 | さゆう | left and right; influence; control; domination |
| 皿 | さら | plate; dish |
| 更に | さらに | furthermore; again; after all; more and more; moreover |
| 去る | さる | to leave; to go away |
| 参考 | さんこう | reference; consultation |
| 賛成 | さんせい | approval; agreement; support; favour |
| 氏 | し | Mr; Mrs; Ms; Miss |
| 幸せ | しあわせ | happiness; good fortune; luck; blessing |
| 直に | じかに | immediately; readily; directly |
| 式 | しき | equation; formula; ceremony |
| 直 | じき | soon; in a moment; before long; shortly |
| 時刻 | じこく | instant; time; moment |
| 思想 | しそう | thought; idea |
| 舌 | した | tongue |
| 従う | したがう | to abide (by the rules); to obey; to follow; to accompany |
| したがって | したがって | therefore; consequently; in accordance with |
| 質 | しつ | quality; nature (of person) |
| 実現 | じつげん | implementation; materialization; realization |
| 実行 | じっこう | practice; performance; execution (e.g. program); realization |
| じっと | じっと | fixedly; firmly; patiently; quietly |
| 実に | じつに | indeed; truly; surely |
| 実は | じつは | as a matter of fact; by the way |
| 支店 | してん | branch store (office) |
| 指導 | しどう | leadership; guidance; coaching |
| 自動 | じどう | automatic; self-motion |
| 品 | しな | thing; article; goods; dignity; article (goods); counter for meal courses |
| 支配 | しはい | rule; control; direction |
| 芝生 | しばふ | lawn |
| 支払 | しはらい | payment |
| 支払う | しはらう | to pay |
| 資本 | しほん | funds; capital |
| しまい | しまい | sisters |
| しまう | しまう | to finish; to close; to do something completely |
| しまった | しまった | Damn it! |
| 自慢 | じまん | pride; boast |
| 事務 | じむ | business; office work |
| 示す | しめす | to denote; to show; to point out; to indicate |
| じゃあ | じゃあ | well; well then |
| 借金 | しゃっきん | debt; loan; liabilities |
| しゃべる | しゃべる | to talk; to chat; to chatter |
| 州 | しゅう | state (of the US, Australia, India, Germany, etc.); province (e.g. of Canada); county (e.g. of the UK); region (e.g. of Italy) |
| 週 | しゅう | week |
| 銃 | じゅう | gun |
| 周囲 | しゅうい | surroundings; circumference; environs |
| 収穫 | しゅうかく | harvest; crop; ingathering |
| 宗教 | しゅうきょう | religion |
| ジュース | ジュース | juice; soft drink; deuce |
| 修正 | しゅうせい | amendment; correction; revision; modification |
| 住宅 | じゅうたく | resident; housing |
| 集団 | しゅうだん | group; mass |
| 収入 | しゅうにゅう | income; receipts; revenue |
| 首相 | しゅしょう | Prime Minister |
| 主張 | しゅちょう | claim; request; insistence; assertion |
| 出版 | しゅっぱん | publication |
| 首都 | しゅと | capital city |
| 主婦 | しゅふ | housewife; mistress |
| 種類 | しゅるい | variety; kind; type |
| 順 | じゅん | order; turn |
| 瞬間 | しゅんかん | moment; second; instant |
| 順調 | じゅんちょう | favourable; doing well; O.K.; all right |
| 順番 | じゅんばん | turn (in line); order of things |
| 小 | しょう | smallness; small item |
| 章 | しょう | chapter; section; medal |
| 賞 | しょう | prize; award |
| 使用 | しよう | use; application; employment; utilization |
| 障害 | しょうがい | obstacle; impediment (fault); damage |
| 乗客 | じょうきゃく | passenger |
| 条件 | じょうけん | conditions; terms |
| 正午 | しょうご | noon; mid-day |
| 正直 | しょうじき | honesty; integrity; frankness |
| 常識 | じょうしき | common sense |
| 少女 | しょうじょ | daughter; young lady; virgin; maiden; little girl |
| 生じる | しょうじる | to produce; to yield; to result from; to arise; to be generated |
| 状態 | じょうたい | condition; situation; circumstances; state |
| 上達 | じょうたつ | improvement; advance; progress |
| 冗談 | じょうだん | jest; joke |
| 商人 | しょうにん | trader; shopkeeper; merchant |
| 少年 | しょうねん | boys; juveniles |
| 商品 | しょうひん | commodity; article of commerce; goods; stock; merchandise |
| 消防 | しょうぼう | fire fighting; fire department |
| 情報 | じょうほう | information; (military) intelligence |
| 証明 | しょうめい | proof; verification |
| 職 | しょく | employment |
| 職業 | しょくぎょう | occupation; business |
| 食卓 | しょくたく | dining table |
| 食品 | しょくひん | commodity; foodstuff |
| 植物 | しょくぶつ | plant; vegetation |
| 食料 | しょくりょう | food |
| 食糧 | しょくりょう | provisions; rations |
| 女子 | じょし | woman; girl |
| 助手 | じょしゅ | helper; helpmeet; assistant; tutor |
| 処理 | しょり | processing; dealing with; treatment; disposition; disposal |
| 知らせ | しらせ | notice |
| 印 | しるし | mark; symbol; evidence |
| 城 | しろ | castle |
| 人生 | じんせい | (human) life (i.e. conception to death) |
| 新鮮 | しんせん | fresh |
| 心臓 | しんぞう | heart |
| 慎重 | しんちょう | discretion; prudence |
| 身長 | しんちょう | height (of body); stature |
| 進歩 | しんぽ | progress; development |
| 親友 | しんゆう | close friend; buddy |
| 心理 | しんり | mentality |
| 図 | ず | figure (e.g. Fig 1); drawing; picture; illustration |
| スイッチ | スイッチ | switch |
| 数字 | すうじ | numeral; figure |
| スープ | スープ | (Western) soup |
| 末 | すえ | the end of; powder |
| 姿 | すがた | figure; shape; appearance |
| 救う | すくう | to rescue from; to help out of |
| 優れる | すぐれる | to surpass; to outstrip; to excel |
| 少しも | すこしも | anything of; not one bit |
| 過ごす | すごす | to pass; to spend; to go through; to tide over |
| 筋 | すじ | muscle; string; line |
| 勧める | すすめる | to recommend; to advise; to encourage; to offer (wine) |
| 進める | すすめる | to advance; to promote; to hasten |
| スター | スター | star |
| スタイル | スタイル | style |
| スタンド | スタンド | stand |
| 頭痛 | ずつう | headache |
| ずっと | ずっと | consecutively; throughout; a lot |
| すてき | すてき | lovely; dreamy; beautiful; great |
| 既に | すでに | already; too late |
| スピーチ | スピーチ | speech |
| 全て | すべて | all; the whole; entirely; in general; wholly |
| 性 | せい | sex; gender |
| 正 | せい | (logical) true; regular |
| 税 | ぜい | tax |
| 性格 | せいかく | character; personality |
| 正確 | せいかく | accurate; punctuality; exactness; authenticity; veracity |
| 世紀 | せいき | century; era |
| 請求 | せいきゅう | claim; demand; application; request |
| 清潔 | せいけつ | clean |
| 制限 | せいげん | restriction; restraint; limitation |
| 精神 | せいしん | mind; soul; heart; spirit; intention |
| 成人 | せいじん | adult |
| 製造 | せいぞう | manufacture; production |
| 制度 | せいど | system; institution; organization |
| 青年 | せいねん | youth; young man |
| 製品 | せいひん | manufactured goods; finished goods |
| 整理 | せいり | sorting; arrangement; adjustment; regulation |
| 咳 | せき | cough |
| 責任 | せきにん | duty; responsibility |
| 石油 | せきゆ | oil; petroleum; kerosene |
| 説 | せつ | theory |
| 絶対 | ぜったい | absolute; unconditional; absoluteness |
| セット | セット | set |
| 設備 | せつび | equipment; device; facilities; installation |
| 善 | ぜん | good; goodness; right; virtue |
| 全 | ぜん | all; whole; entire; complete; overall; pan |
| 全員 | ぜんいん | all members (unanimity); all hands; the whole crew |
| 全国 | ぜんこく | country-wide; nation-wide; whole country; national |
| 前者 | ぜんしゃ | the former |
| 前進 | ぜんしん | advance; drive; progress |
| センター | センター | a center |
| 選択 | せんたく | selection; choice |
| 操作 | そうさ | operation; management; processing |
| 想像 | そうぞう | imagination; guess |
| 装置 | そうち | equipment; installation; apparatus |
| 速度 | そくど | speed; velocity; rate |
| 底 | そこ | bottom; sole |
| そして | そして | and |
| 注ぐ | そそぐ | to pour (into); to irrigate; to pay; to fill; to feed (e.g. a fire) |
| 備える | そなえる | to furnish; to provide for; to equip; to install |
| ソファー | ソファー | sofa; couch |
| 粗末 | そまつ | crude; rough; plain; humble |
| それぞれ | それぞれ | each; every; either; respectively; severally |
| それとも | それとも | or; or else |
| 損 | そん | loss; disadvantage |
| 存在 | そんざい | existence; being |
| 尊重 | そんちょう | respect; esteem; regard |
| 他 | た | other (esp. places and things) |
| 田 | た | rice field |
| 対 | たい | versus; against; vs.; v. |
| 大 | だい | large; big; great; huge |
| 題 | だい | title; subject; theme; topic |
| 体育 | たいいく | physical education; gymnastics; athletics |
| 体温 | たいおん | temperature (body) |
| 大気 | たいき | atmosphere |
| 代金 | だいきん | price; payment; cost; charge |
| 滞在 | たいざい | stay; sojourn |
| 大使 | たいし | ambassador |
| 大した | たいした | considerable; great; important; significant; a big deal |
| 大臣 | だいじん | cabinet minister |
| 対する | たいする | to face; to confront; to oppose |
| 態度 | たいど | attitude; manner |
| 代表 | だいひょう | representative; representation; delegation; type; example; model |
| 逮捕 | たいほ | arrest; apprehension; capture |
| ダイヤ | ダイヤ | dyer; diagram; (railway) schedule; diamond |
| 太陽 | たいよう | sun; solar |
| 平ら | たいら | flatness; level; smooth; calm; plain |
| 代理 | だいり | representation; agency; proxy; deputy; agent |
| 倒す | たおす | to throw down; to beat; to bring down; to blow down |
| 互い | たがい | mutual; reciprocal |
| 宝 | たから | treasure |
| 宅 | たく | house; home; husband |
| だけど | だけど | however |
| 多少 | たしょう | more or less; somewhat; a little; some |
| ただ | ただ | free of charge; mere; sole; only; usual; common |
| 戦い | たたかい | battle; fight; struggle; conflict |
| 戦う | たたかう | to fight; to battle; to combat |
| 立ち上がる | たちあがる | to stand up |
| 立場 | たちば | standpoint; position; situation |
| 経つ | たつ | to pass; to lapse |
| 達する | たっする | to reach; to get to |
| だって | だって | but; because; even; also; too |
| たっぷり | たっぷり | full; in plenty; ample |
| たとえ | たとえ | simile; metaphor; allegory |
| 他人 | たにん | another person; unrelated person; outsider; stranger |
| 種 | たね | seed; material; cause; source |
| 束 | たば | handbreadth; bundle |
| 度 | たび | time (three times, each time, etc.); times |
| 旅 | たび | travel; trip; journey |
| たびたび | たびたび | often; repeatedly; frequently |
| 玉 | たま | ball; sphere; coin |
| 弾 | たま | bullet; shot; shell |
| たまらない | たまらない | intolerable; unbearable; unendurable |
| 黙る | だまる | to be silent |
| 試し | ためし | trial; test |
| 試す | ためす | to attempt; to test |
| 便り | たより | news; tidings; information; correspondence; letter |
| 頼る | たよる | to rely on; to have recourse to; to depend on |
| 誰か | だれか | someone; somebody |
| 段 | だん | step; stair; flight of steps; grade; rank; level |
| 単語 | たんご | word; vocabulary; (usually) single-character word |
| 男子 | だんし | youth; young man |
| 単純 | たんじゅん | simplicity |
| 誕生 | たんじょう | birth |
| ダンス | ダンス | dance |
| 団体 | だんたい | organization; association |
| 単に | たんに | simply; merely; only; solely |
| 地 | ち | earth |
| 地域 | ちいき | area; region |
| 知恵 | ちえ | wisdom; wit; sagacity; sense; intelligence; advice |
| 地下 | ちか | basement; underground |
| 違い | ちがい | difference; discrepancy |
| 違いない | ちがいない | (phrase) sure; no mistaking it; for certain |
| 近頃 | ちかごろ | lately; recently; nowadays |
| 地球 | ちきゅう | the earth |
| 遅刻 | ちこく | lateness; late coming |
| 父親 | ちちおや | father |
| 知能 | ちのう | intelligence; brains |
| 地方 | ちほう | area; locality; district; region; the coast |
| 茶 | ちゃ | tea |
| チャンス | チャンス | chance; opportunity |
| ちゃんと | ちゃんと | perfectly; properly; exactly |
| 注 | ちゅう | annotation; explanatory note |
| 中央 | ちゅうおう | centre; central; center; middle |
| 中学 | ちゅうがく | middle school; junior high school |
| 中古 | ちゅうこ | used; second-hand; old |
| 中止 | ちゅうし | suspension; stoppage; discontinuance; interruption |
| 昼食 | ちゅうしょく | lunch; midday meal |
| 中心 | ちゅうしん | center; core; heart; pivot; emphasis; balance |
| 長期 | ちょうき | long time period |
| 調子 | ちょうし | tune; tone; key |
| 頂上 | ちょうじょう | top; summit; peak |
| ちょうだい | ちょうだい | please do for me (preceded by -te); reception; being given; get |
| 通学 | つうがく | commuting to school |
| 通行 | つうこう | passage; passing |
| 通じる | つうじる | to run to; to lead to; to communicate; to understand |
| 捕まる | つかまる | to be caught; to be arrested |
| 掴む | つかむ | to seize; to catch; to grasp |
| 疲れ | つかれ | tiredness; fatigue |
| 次々 | つぎつぎ | in succession; one by one |
| 就く | つく | to settle in (place); to take (seat, position); to study (under teacher) |
| 土 | つち | earth; soil |
| 続き | つづき | sequel; continuation |
| 包み | つつみ | bundle; package; parcel; bale |
| 勤め | つとめ | service; duty; business; responsibility; task; Buddhist religious services |
| 務め | つとめ | service; duty; Buddhist religious services |
| 常に | つねに | always; constantly |
| 罪 | つみ | crime; fault; indiscretion |
| 詰める | つめる | to pack; to shorten; to work out (details) |
| 釣 | つり | fishing; angling |
| 連れ | つれ | companion; company |
| 出会い | であい | meeting; rendezvous; encounter |
| 出会う | であう | to meet by chance; to come across; to happen to encounter |
| 程度 | ていど | degree; amount; grade; standard; of the order of (following a number) |
| 停留所 | ていりゅうじょ | bus or tram stop |
| デート | デート | date; go on a date |
| 敵 | てき | enemy; rival |
| 出来事 | できごと | incident; affair; happening; event |
| 適度 | てきど | moderate |
| 適用 | てきよう | applying |
| ですから | ですから | therefore |
| 鉄 | てつ | iron |
| 手伝い | てつだい | help; helper; assistant |
| 徹夜 | てつや | all night; all night vigil; sleepless night |
| 手間 | てま | time; labour |
| 電子 | でんし | electron |
| テント | テント | tent |
| 伝統 | でんとう | tradition; convention |
| 天然 | てんねん | nature; spontaneity |
| 問い | とい | question; query |
| 答案 | とうあん | examination paper; examination script |
| どうか | どうか | copper coin |
| 動詞 | どうし | verb |
| どうしても | どうしても | by all means; at any cost; no matter what |
| 道路 | どうろ | road; highway |
| 通す | とおす | to let pass; to overlook; to continue |
| 都会 | とかい | city |
| 解く | とく | to unfasten |
| 独身 | どくしん | bachelorhood; single; unmarried; celibate |
| 独特 | どくとく | peculiarity; uniqueness; characteristic |
| 解ける | とける | to come untied; to come apart |
| どこか | どこか | somewhere; anywhere |
| ところが | ところが | however; while; even if |
| ところで | ところで | by the way; even if; no matter what |
| 登山 | とざん | mountain-climbing |
| 都市 | とし | town; city; municipal; urban |
| 図書 | としょ | books |
| 年寄 | としより | old people; the aged |
| 閉じる | とじる | to close (e.g. book, eyes); to shut |
| 途端 | とたん | just (now, at the moment, etc.) |
| 土地 | とち | plot of land; lot; soil |
| トップ | トップ | top |
| 友 | とも | friend; companion; pal |
| 共に | ともに | sharing with; participate in |
| 土曜 | どよう | Saturday |
| トラック | トラック | truck; (running) track |
| ドラマ | ドラマ | drama |
| ドレス | ドレス | dress |
| 取れる | とれる | to come off; to be taken off; to be removed |
| 泥 | どろ | mud |
| とんでもない | とんでもない | unexpected; offensive; What a thing to say!; No way! |
| トンネル | トンネル | tunnel |
| 名 | な | name; reputation |
| 仲 | なか | relation; relationship |
| 流す | ながす | to drain; to float; to shed (blood, tears); to cruise (e.g. taxi) |
| 半ば | なかば | middle; half; semi; halfway; partly |
| 眺め | ながめ | scene; view; prospect; outlook |
| 眺める | ながめる | to view; to gaze at |
| 流れ | ながれ | stream; current |
| 流れる | ながれる | to stream; to flow; to run (ink); to be washed away |
| なぜなら | なぜなら | because |
| 何か | なにか | something |
| なにも | なにも | nothing |
| 鍋 | なべ | saucepan; pot |
| 波 | なみ | wave |
| 涙 | なみだ | tear |
| 悩む | なやむ | to be worried; to be troubled |
| 縄 | なわ | rope; hemp |
| 何で | なんで | Why?; What for? |
| 何でも | なんでも | by all means; everything |
| 何とか | なんとか | somehow; anyhow; one way or another |
| 似合う | にあう | to suit; to match; to become; to be like |
| 苦手 | にがて | poor (at); weak (in); dislike (of) |
| 日 | にち | day (of the month); counter for days; Sunday (abbreviation) |
| 日常 | にちじょう | ordinary; regular; everyday; usual |
| 日曜 | にちよう | Sunday |
| 日中 | にっちゅう | daytime; broad daylight |
| 日本 | にっぽん | Japan |
| 入場 | にゅうじょう | entrance; admission; entering |
| 人気 | にんき | popularity; public favor |
| 人間 | にんげん | human being; man; person |
| 抜く | ぬく | to extract; to omit; to surpass; to draw out; to unplug |
| 布 | ぬの | cloth |
| ね | ね | value; price; cost; worth; merit |
| 根 | ね | root |
| 願い | ねがい | desire; wish; request |
| 願う | ねがう | to desire; to wish; to request |
| 熱中 | ねっちゅう | nuts!; enthusiasm; zeal; mania |
| 年間 | ねんかん | year |
| 年中 | ねんじゅう | whole year; always; everyday |
| 年齢 | ねんれい | age; years |
| 野 | の | field |
| 能 | のう | being skilled in; nicely; properly |
| 農家 | のうか | farmer; farm family |
| 能力 | のうりょく | ability; faculty |
| 残り | のこり | remnant; residue; remaining; left-over |
| 乗せる | のせる | to place on (something); to take on board; to give a ride |
| 除く | のぞく | to remove; to exclude; to except |
| 望む | のぞむ | to desire; to wish for; to see; to command (a view of) |
| 後 | のち | afterwards; since then; in the future |
| 伸ばす | のばす | to lengthen; to stretch; to reach out; to grow (beard) |
| 伸びる | のびる | to stretch; to extend; to make progress; to grow (beard, body height) |
| 述べる | のべる | to state; to express; to mention |
| 場 | ば | place; field (physics) |
| パーセント | パーセント | percent |
| 灰 | はい | ash |
| ハイキング | ハイキング | hiking |
| 配達 | はいたつ | delivery; distribution |
| パイプ | パイプ | pipe; tube; channels; official or otherwise |
| 俳優 | はいゆう | actor; actress; player; performer |
| パイロット | パイロット | pilot |
| 墓 | はか | grave; tomb |
| 計る | はかる | to measure; to weigh; to survey |
| 吐く | はく | to breathe; to tell (lies); to vomit; to disgorge |
| 破産 | はさん | (personal) bankruptcy |
| 端 | はし | end (e.g. of street); edge; tip; margin; point |
| 始まり | はじまり | origin; beginning |
| 外す | はずす | to unfasten; to remove |
| 肌 | はだ | skin |
| 畑 | はたけ | field |
| 働き | はたらき | work; labor |
| バッグ | バッグ | bag; bug |
| 発見 | はっけん | discovery; detection; finding |
| 発車 | はっしゃ | departure of a vehicle |
| 発達 | はったつ | development; growth |
| 発明 | はつめい | invention |
| 離れる | はなれる | to be separated from; to leave; to go away; to be a long way off |
| 羽 | はね | feather; plume; down |
| 幅 | はば | width; breadth |
| 母親 | ははおや | mother |
| 省く | はぶく | to omit; to eliminate; to curtail; to economize |
| 場面 | ばめん | scene; setting (e.g. of novel) |
| 原 | はら | field; plain; prairie; tundra; moor; wilderness |
| 腹 | はら | abdomen; belly; stomach |
| 針 | はり | needle; hand (e.g. clock) |
| 張る | はる | to stick; to paste |
| 番 | ばん | number (in a series) |
| 範囲 | はんい | extent; scope; sphere; range |
| 販売 | はんばい | sale; selling; marketing |
| 灯 | ひ | light |
| ビール | ビール | beer |
| 被害 | ひがい | damage |
| 比較 | ひかく | comparison |
| 轢く | ひく | to run somebody over (with vehicle); to knock someone down |
| 悲劇 | ひげき | tragedy |
| 飛行 | ひこう | aviation |
| 非常 | ひじょう | emergency; extraordinary; unusual |
| 日付 | ひづけ | date; dating |
| 必死 | ひっし | inevitable death; desperation; frantic; inevitable result |
| 否定 | ひてい | negation; denial; repudiation |
| 一言 | ひとこと | single word |
| 一人一人 | ひとりひとり | one by one; each; one at a time |
| 秘密 | ひみつ | secret; secrecy |
| 微妙 | びみょう | delicate; subtle |
| 表 | ひょう | table (e.g. Tab 1); chart; list |
| 秒 | びょう | second (60th min) |
| 表現 | ひょうげん | expression; presentation; representation (math) |
| 表情 | ひょうじょう | facial expression |
| 評判 | ひょうばん | fame; reputation; popularity; arrant |
| 広がる | ひろがる | to spread (out); to extend; to stretch; to reach to; to get around |
| 瓶 | びん | bottle |
| 便 | びん | flight (e.g. airline flight); trip (e.g. train trip); sailing (e.g. ferry voyage); service |
| 不 | ふ | un; non; negative prefix |
| 風景 | ふうけい | scenery |
| 不可 | ふか | wrong; bad; improper; unjustifiable; inadvisable |
| 服装 | ふくそう | garments |
| 含む | ふくむ | to hold in the mouth; to bear in mind |
| 節 | ふし | tune; tone; knot; knob; point |
| 不思議 | ふしぎ | mystery; curiosity |
| 不正 | ふせい | injustice; unfairness |
| 防ぐ | ふせぐ | to defend (against); to protect; to prevent |
| 不足 | ふそく | insufficiency; shortage; deficiency; lack; dearth |
| 普段 | ふだん | usually; habitually; ordinarily; always |
| 打つ | ぶつ | to hit; to strike |
| 物質 | ぶっしつ | material; substance |
| 筆 | ふで | writing brush |
| 船 | ふね | ship; boat; watercraft; shipping; vessel; steamship |
| 部分 | ぶぶん | portion; section; part |
| 不満 | ふまん | dissatisfaction; displeasure; discontent; complaints; unhappiness |
| プラス | プラス | plus |
| プラン | プラン | plan |
| 振る | ふる | to wave; to shake; to swing; to sprinkle; to cast (actor); to allocate (work) |
| 文 | ぶん | sentence |
| 雰囲気 | ふんいき | atmosphere (e.g. musical); mood; ambience |
| 分野 | ぶんや | field; sphere; realm; division; branch |
| 平均 | へいきん | equilibrium; balance; average; mean |
| 平和 | へいわ | peace; harmony |
| 別に | べつに | (not) particularly; nothing |
| 減らす | へらす | to abate; to decrease; to diminish; to shorten |
| ベルト | ベルト | Belt for western clothes |
| ペンキ | ペンキ | paint (nl: pek) |
| ベンチ | ベンチ | bench |
| 弁当 | べんとう | box lunch |
| 法 | ほう | Act (law: the X Act) |
| 棒 | ぼう | pole; rod; stick |
| 方向 | ほうこう | direction; course; way |
| 宝石 | ほうせき | gem; jewel |
| 訪問 | ほうもん | call; visit |
| 保証 | ほしょう | guarantee; security; assurance; pledge; warranty |
| 炎 | ほのお | flame |
| 本人 | ほんにん | the person himself |
| 本物 | ほんもの | genuine article |
| マイク | マイク | mike |
| 迷子 | まいご | lost (stray) child |
| 任せる | まかせる | to entrust to another; to leave to |
| 幕 | まく | curtain; bunting; act (in play) |
| 負け | まけ | defeat; loss; losing (a game) |
| まさに | まさに | correctly; surely |
| 増す | ます | to increase; to grow |
| マスター | マスター | proprietor; manager; barowner; master (e.g. arts, science) |
| 街 | まち | town; street; road |
| 間違い | まちがい | mistake |
| 真っ赤 | まっか | deep red; flushed (of face) |
| 全く | まったく | really; truly; entirely; completely |
| 祭 | まつり | festival; feast |
| 学ぶ | まなぶ | to study (in depth); to learn; to take lessons in |
| 真似 | まね | mimicry; imitation; behavior; pretense |
| 招く | まねく | to invite |
| 豆 | まめ | beans; peas |
| 丸 | まる | circle; full (month); perfection; purity; suffix for ship names |
| まるで | まるで | quite; entirely; completely |
| 回す | まわす | to turn; to revolve |
| 回り | まわり | circumference; surroundings; circulation |
| 実 | み | fruit; nut; seed; content; good result |
| 身 | み | body; main part; oneself; sword |
| 見送り | みおくり | seeing one off; farewell; escort |
| 味方 | みかた | friend; ally; supporter |
| 密 | みつ | dense; thick; crowded |
| 認める | みとめる | to recognize; to appreciate; to approve; to admit; to notice |
| 見舞い | みまい | enquiry; expression of sympathy; expression of concern |
| 都 | みやこ | capital |
| 妙 | みょう | strange; unusual |
| 未来 | みらい | future (life, tense) |
| ミルク | ミルク | milk |
| 無 | む | nothing; naught; nil; zero |
| 向かい | むかい | facing; opposite; across the street; other side |
| 迎え | むかえ | meeting; person sent to pick up an arrival |
| 向く | むく | to face |
| 向ける | むける | to turn towards; to point |
| 無視 | むし | disregard; ignore |
| 寧ろ | むしろ | rather; better; instead |
| 結ぶ | むすぶ | to tie; to bind; to link |
| 無駄 | むだ | futility; uselessness |
| 夢中 | むちゅう | daze; (in a) trance; ecstasy; delirium; engrossment |
| 胸 | むね | breast; chest |
| 名人 | めいじん | master; expert |
| 命令 | めいれい | order; command; decree; directive; (software) instruction |
| 迷惑 | めいわく | trouble; bother; annoyance |
| 飯 | めし | (slang) meals; food |
| 滅多に | めったに | rarely (with neg. verb); seldom |
| 面 | めん | face; mug; surface; facial features; mask; face guard; side or facet; corner; page |
| 免許 | めんきょ | license; permit; licence; certificate |
| メンバー | メンバー | member |
| 申し訳 | もうしわけ | apology; excuse |
| 燃える | もえる | to burn |
| 目的 | もくてき | purpose; goal; aim; objective; intention |
| 木曜 | もくよう | Thursday |
| 文字 | もじ | letter (of alphabet); character |
| もしも | もしも | if |
| 用いる | もちいる | to use; to make use of |
| 尤も | もっとも | quite right; plausible; natural; but then; although |
| 基 | もと | basis |
| 元 | もと | origin; original; former |
| 素 | もと | origin; source; beginning |
| 戻す | もどす | to restore; to put back; to return |
| 基づく | もとづく | to be grounded on; to be based on; to be due to; to originate from |
| 求める | もとめる | to seek; to request; to demand; to want; to wish for; to search for; to pursue (pleasure); to hunt (a job) |
| 者 | もの | person |
| 物語 | ものがたり | tale; story; legend |
| 文句 | もんく | phrase; complaint |
| 役 | やく | use; service; role; position |
| 約 | やく | approximately; about; some |
| 役割 | やくわり | part; assigning (allotment of) parts; role; duties |
| 宿 | やど | inn; lodging |
| 屋根 | やね | roof |
| 破る | やぶる | to tear; to violate; to defeat; to smash; to destroy |
| 辞める | やめる | to retire |
| 唯一 | ゆいいつ | only; sole; unique |
| 勇気 | ゆうき | courage; bravery; valour; nerve; boldness |
| 有効 | ゆうこう | validity; availability; effectiveness |
| 優秀 | ゆうしゅう | superiority; excellence |
| 友情 | ゆうじょう | friendship; fellowship |
| 友人 | ゆうじん | friend |
| 郵便 | ゆうびん | mail; postal service |
| 夕べ | ゆうべ | evening |
| 有利 | ゆうり | advantageous; better; profitable; lucrative |
| 床 | ゆか | floor |
| 譲る | ゆずる | to turn over; to assign; to hand over |
| よい | よい | good; nice; pleasant; ok |
| 酔う | よう | to get drunk; to become intoxicated |
| 様 | よう | way; manner; kind |
| 容易 | ようい | easy; simple; plain |
| 陽気 | ようき | season; weather; cheerfulness |
| 様子 | ようす | aspect; state; appearance |
| 要素 | ようそ | element |
| 曜日 | ようび | day of the week |
| ヨーロッパ | ヨーロッパ | Europe |
| 止す | よす | to cease; to abolish; to resign; to give up |
| 夜中 | よなか | midnight; dead of night |
| 予報 | よほう | forecast; prediction |
| 読み | よみ | reading |
| 嫁 | よめ | bride; daughter-in-law |
| 余裕 | よゆう | surplus; composure; margin; room; time; allowance; scope; rope |
| 喜び | よろこび | (a) joy; (a) delight; rapture; pleasure; gratification; rejoicing; congratulations; felicitations |
| よろしく | よろしく | well; properly; suitably; best regards; please remember me |
| 来 | らい | for (10 days); next (year) |
| 楽 | らく | comfort; ease |
| 利口 | りこう | clever; shrewd; bright; sharp; wise; intelligent |
| 離婚 | りこん | divorce |
| 理想 | りそう | ideal |
| 率 | りつ | rate; ratio; proportion; percentage |
| 料金 | りょうきん | fee; charge; fare |
| 例 | れい | instance; example; case |
| 礼 | れい | expression of gratitude |
| 礼儀 | れいぎ | manners; courtesy; etiquette |
| 冷静 | れいせい | calm; composure; coolness; serenity |
| 列 | れつ | queue; line; row |
| 列車 | れっしゃ | train (ordinary) |
| 連想 | れんそう | association (of ideas); suggestion |
| 労働 | ろうどう | manual labor; toil; work |
| 輪 | わ | ring; hoop; circle |
| ワイン | ワイン | wine |
| 別れ | わかれ | parting; separation; farewell |
| 脇 | わき | side |
| 分ける | わける | to divide; to separate |
| 僅か | わずか | only; merely; a little; small quantity |
| 笑い | わらい | laugh; laughter; smile |
| 悪口 | わるくち | abuse; insult; slander; evil speaking |
