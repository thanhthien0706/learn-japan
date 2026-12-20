export type Kana = { char: string; romaji: string };
type Row = { id: string; hira: string; romaji: string };

const rows: Row[] = [
  { id: 'a', hira: 'あ い う え お', romaji: 'a i u e o' },
  { id: 'ka', hira: 'か き く け こ', romaji: 'ka ki ku ke ko' },
  { id: 'sa', hira: 'さ し す せ そ', romaji: 'sa shi su se so' },
  { id: 'ta', hira: 'た ち つ て と', romaji: 'ta chi tsu te to' },
  { id: 'na', hira: 'な に ぬ ね の', romaji: 'na ni nu ne no' },
  { id: 'ha', hira: 'は ひ ふ へ ほ', romaji: 'ha hi fu he ho' },
  { id: 'ma', hira: 'ま み む め も', romaji: 'ma mi mu me mo' },
  { id: 'ya', hira: 'や ゆ よ', romaji: 'ya yu yo' },
  { id: 'ra', hira: 'ら り る れ ろ', romaji: 'ra ri ru re ro' },
  { id: 'wa', hira: 'わ を ん', romaji: 'wa wo n' },
  { id: 'ga', hira: 'が ぎ ぐ げ ご', romaji: 'ga gi gu ge go' },
  { id: 'za', hira: 'ざ じ ず ぜ ぞ', romaji: 'za ji zu ze zo' },
  { id: 'da', hira: 'だ ぢ づ で ど', romaji: 'da ji zu de do' },
  { id: 'ba', hira: 'ば び ぶ べ ぼ', romaji: 'ba bi bu be bo' },
  { id: 'pa', hira: 'ぱ ぴ ぷ ぺ ぽ', romaji: 'pa pi pu pe po' },
  { id: 'yoon', hira: 'きゃ きゅ きょ しゃ しゅ しょ ちゃ ちゅ ちょ にゃ にゅ にょ ひゃ ひゅ ひょ みゃ みゅ みょ りゃ りゅ りょ ぎゃ ぎゅ ぎょ じゃ じゅ じょ びゃ びゅ びょ ぴゃ ぴゅ ぴょ',
    romaji: 'kya kyu kyo sha shu sho cha chu cho nya nyu nyo hya hyu hyo mya myu myo rya ryu ryo gya gyu gyo ja ju jo bya byu byo pya pyu pyo' },
];

/** Katakana nằm cách Hiragana đúng 0x60 trong Unicode */
const toKatakana = (s: string) => s.replace(/[ぁ-ゖ]/g, (c) => String.fromCharCode(c.charCodeAt(0) + 0x60));

export function kanaList(script: 'hiragana' | 'katakana', groups: string[]): Kana[] {
  return groups.flatMap((g) => {
    const row = rows.find((r) => r.id === g);
    if (!row) throw new Error(`Không có hàng kana ${g}`);
    const romaji = row.romaji.split(' ');
    return row.hira.split(' ').map((c, i) => ({ char: script === 'katakana' ? toKatakana(c) : c, romaji: romaji[i] }));
  });
}

export const KANA_NOTES: Record<string, string[]> = {
  yoon: [
    'Âm ghép: chữ cột i ghép với ゃ, ゅ, ょ viết nhỏ, đọc liền thành một nhịp (きゃ = kya).',
    'Âm ngắt っ / ッ viết nhỏ: ngắt một nhịp và gấp đôi phụ âm sau (きって = kitte).',
    'Trường âm: kéo dài nguyên âm thêm một nhịp (おかあさん, がっこう). Katakana dùng dấu ー (コーヒー).',
  ],
  ga: ['Âm đục thêm dấu ゛ (ten-ten): k→g, s→z, t→d, h→b.'],
  pa: ['Âm bán đục thêm dấu ゜ (maru): h→p.'],
};
