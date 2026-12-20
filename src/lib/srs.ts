/** Lịch ôn tập ngắt quãng (hộp Leitner). Hàm thuần, không đụng tới trình duyệt. */

/** Số ngày chờ sau lần nhớ đúng thứ 1, 2, ... liên tiếp */
export const INTERVALS = [1, 3, 7, 14, 30, 60];
export const NEW_PER_DAY = 20;
export const REVIEWS_PER_DAY = 100;

export type CardState = {
  box: number;
  /** ngày đến hạn, YYYY-MM-DD theo giờ máy */
  due: string;
  /** ngày chấm gần nhất; rỗng nếu chưa chấm lần nào */
  last: string;
  /** ngày đầu tiên thẻ được học như thẻ mới */
  first: string;
};
export type Srs = Record<string, CardState>;

const pad = (n: number) => String(n).padStart(2, '0');
export const dateKey = (d: Date) => `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
export function addDays(date: string, n: number): string {
  const [y, m, d] = date.split('-').map(Number);
  return dateKey(new Date(y, m - 1, d + n));
}

/** Chấm một thẻ. Quên: về hộp 0 và còn đến hạn ngay hôm nay. */
export function grade(state: CardState | undefined, ok: boolean, today: string): CardState {
  const first = state ? state.first : today;
  if (!ok) return { box: 0, due: today, last: today, first };
  const box = Math.min((state?.box ?? 0) + 1, INTERVALS.length);
  return { box, due: addDays(today, INTERVALS[box - 1]), last: today, first };
}

/** Câu trắc nghiệm trả lời sai ở bài học: đưa vào hàng ôn, không tính là thẻ mới */
export function missed(state: CardState | undefined, today: string): CardState {
  return { box: 0, due: today, last: state?.last ?? '', first: state?.first ?? '' };
}

/**
 * Hàng ôn của hôm nay. `ids` là mọi thẻ đã mở khoá, theo thứ tự học.
 * Thẻ đến hạn lâu nhất đi trước, sau đó tới thẻ mới.
 */
export function buildQueue(ids: string[], srs: Srs, today: string): string[] {
  const states = Object.values(srs);
  const newToday = states.filter((s) => s.first === today).length;
  const reviewedToday = states.filter((s) => s.last === today && s.first !== today).length;

  const due = ids.filter((id) => srs[id] && srs[id].due <= today);
  // Thẻ vừa quên trong hôm nay đã tính vào giới hạn nên luôn được giữ lại
  const again = due.filter((id) => srs[id].last === today);
  const waiting = due
    .filter((id) => srs[id].last !== today)
    .sort((a, b) => srs[a].due.localeCompare(srs[b].due))
    .slice(0, Math.max(0, REVIEWS_PER_DAY - reviewedToday));

  const fresh = ids
    .filter((id) => !srs[id] && writingReady(id, srs, today))
    .slice(0, Math.max(0, NEW_PER_DAY - newToday));
  return [...waiting, ...fresh, ...again];
}

/**
 * Thẻ viết kanji chỉ mở sau khi mặt chữ đã học từ một ngày trước đó.
 * Không xét kết quả ôn hôm nay, để hàng ôn không đổi giữa chừng.
 */
function writingReady(id: string, srs: Srs, today: string): boolean {
  const m = id.match(/^(n\d):r:(.+)$/);
  if (!m) return true;
  const read = srs[`${m[1]}:k:${m[2]}`];
  return !!read && read.first !== '' && read.first < today;
}
