import type { Lesson } from './types';

const ENTITY: Record<string, string> = { '&amp;': '&', '&lt;': '<', '&gt;': '>', '&quot;': '"', '&nbsp;': ' ', '&#39;': "'" };

/** Chữ thuần của một đoạn HTML tiếng Nhật: bỏ furigana (<rt>), nút bấm và thẻ, giải mã ký tự đặc biệt */
export function plainJa(html: string): string {
  return html
    .replace(/<button[\s\S]*?<\/button>/gi, '')
    .replace(/<rt>[\s\S]*?<\/rt>|<rp>[\s\S]*?<\/rp>/gi, '')
    .replace(/<[^>]+>/g, '')
    .replace(/&(?:amp|lt|gt|quot|nbsp|#39);/g, (m) => ENTITY[m])
    .replace(/\s+/g, ' ')
    .trim();
}

/** Lời thoại để đọc mẫu: bỏ nhãn người nói như “女：” hay “男：” */
export function spoken(html: string): string {
  const bare = html.replace(/<rt>[\s\S]*?<\/rt>|<\/?ruby>/gi, ''); // nhãn người nói có thể mang furigana
  return plainJa(bare.replace(/<strong>[^<]{0,6}[：:]\s*<\/strong>/g, ''));
}

export type Sentence = { text: string; html: string; vi: string };

/** Số câu của nhiệm vụ luyện nói mỗi ngày */
export const DAILY_SENTENCES = 10;

const JA = /[぀-ヿ一-龯]/;
const VI = /[À-ỹĐđ]/;
// Ví dụ ngữ pháp: <div lang="ja">câu</div>, có thể kèm <div>romaji</div><div>nghĩa</div>
const EXAMPLE = /<(div|span)(?: lang="ja")?>((?:(?!<\/?(?:div|span)\b)[\s\S])*?)<\/\1>(?:\s*<div[^>]*>(?:(?!<\/?div)[\s\S])*?<\/div>\s*<div>((?:(?!<\/?div)[\s\S])*?)<\/div>)?/g;

/** Một câu đủ ngắn để nhại: có chữ Nhật, không lẫn tiếng Việt, mẫu câu hay chỗ trống */
const speakable = (text: string) => text.length >= 5 && text.length <= 45 && JA.test(text) && !VI.test(text) && !/[~〜＿_→+＋/／]/.test(text);

/** Các câu có thể luyện nói trong một bài: ví dụ từ vựng, ví dụ ngữ pháp, lời thoại nghe */
export function sentencesOf(lesson: Lesson): Sentence[] {
  const out: Sentence[] = [];
  // Đề thi đầy đủ: không đưa lời thoại ra luyện nói trước khi người học làm đề
  if (lesson.blocks.some((b) => b.t === 'section')) return out;
  const add = (text: string, html: string, vi: string) => { if (speakable(text)) out.push({ text, html, vi }); };
  for (const b of lesson.blocks) {
    if (b.t === 'words') for (const w of b.items) add(plainJa(w.example), w.example, w.exampleVi);
    if (b.t === 'listen') {
      // Bỏ lời xướng đề, số đáp án và ghi chú. Bản dịch chỉ dùng khi khớp từng dòng.
      const aligned = b.vi.length === b.lines.length;
      b.lines.forEach((l, i) => {
        const text = spoken(l);
        if (!/^(質問|※|[0-9０-９])/.test(text)) add(text, l.replace(/<button[\s\S]*?<\/button>/gi, ''), aligned ? plainJa(b.vi[i]) : '');
      });
    }
    if (b.t === 'html') {
      for (const m of b.html.matchAll(EXAMPLE)) {
        const html = m[2].replace(/<button[\s\S]*?<\/button>/gi, '');
        const text = plainJa(html);
        const vi = plainJa(m[3] ?? '');
        if (/[。？！?!]$/.test(text)) add(text, html, VI.test(vi) ? vi : '');
      }
    }
  }
  return out;
}

/** Chọn câu cho một ngày: ưu tiên bài của hôm nay, thiếu thì bù câu của các ngày trước */
export function pickSentences(today: Sentence[], earlier: Sentence[], n = DAILY_SENTENCES): Sentence[] {
  const unique = (list: Sentence[], seen: Set<string>) => list.filter((s) => !seen.has(s.text) && !!seen.add(s.text));
  const spread = (list: Sentence[], k: number) => (list.length <= k ? list : Array.from({ length: k }, (_, i) => list[Math.floor((i * list.length) / k)]));
  const seen = new Set<string>();
  const own = spread(unique(today, seen), n);
  return [...own, ...spread(unique(earlier, seen), n - own.length)];
}
