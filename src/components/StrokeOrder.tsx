'use client';

/** Đường nét của từng chữ theo đúng thứ tự viết, toạ độ trên khung 109×109 (KanjiVG) */
export type Strokes = Record<string, string[]>;

const STEP = 0.9; // giây giữa hai nét liên tiếp
const DRAW = 0.7; // giây để chạy xong một nét

let cache: Promise<Strokes> | null = null;

/** Chỉ tải khi người học bấm xem, một lần cho cả phiên */
export function loadStrokes(): Promise<Strokes> {
  cache ??= fetch('/strokes.json').then((r) => {
    if (!r.ok) throw new Error(String(r.status));
    return r.json() as Promise<Strokes>;
  }).catch((e) => { cache = null; throw e; });
  return cache;
}

/** Điểm đặt bút: hai số đầu tiên của đường nét */
const start = (d: string) => d.match(/-?\d*\.?\d+/g)!.slice(0, 2).map(Number);

/** Vẽ lần lượt từng nét, kèm số thứ tự ở điểm bắt đầu. `offset` là số nét đã chạy ở các ô trước. */
export default function StrokeOrder({ paths, offset }: { paths: string[]; offset: number }) {
  return (
    <svg className="pointer-events-none absolute inset-[12%] h-[76%] w-[76%] overflow-visible" viewBox="0 0 109 109" aria-hidden>
      {paths.map((d, i) => (
        <path key={i} d={d} pathLength={1} className="stroke-anim" style={{ animationDelay: `${(offset + i) * STEP}s`, animationDuration: `${DRAW}s` }} />
      ))}
      {paths.map((d, i) => {
        const [x, y] = start(d);
        return (
          <g key={i} className="stroke-num" style={{ animationDelay: `${(offset + i) * STEP}s` }}>
            <circle cx={x} cy={y} r={5} fill="var(--accent)" />
            <text x={x} y={y} dy="0.35em" textAnchor="middle" fontSize={7} fontWeight={700} fill="var(--surface)">{i + 1}</text>
          </g>
        );
      })}
    </svg>
  );
}
