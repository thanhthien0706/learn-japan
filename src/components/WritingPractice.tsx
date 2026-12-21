'use client';
import { ChevronLeft, ChevronRight } from 'lucide-react';
import { useState } from 'react';
import WritingCanvas from './WritingCanvas';

/** Chọn lần lượt từng chữ/từ để viết */
export default function WritingPractice({ items, index, onIndexChange }: {
  items: { text: string; hint?: string }[];
  /** Truyền cả hai khi nơi khác cũng cần chọn chữ đang viết */
  index?: number; onIndexChange?: (i: number) => void;
}) {
  const [own, setOwn] = useState(0);
  const i = index ?? own;
  const setI = onIndexChange ?? setOwn;
  const item = items[Math.min(i, items.length - 1)];
  if (!item) return null;
  return (
    <div className="card space-y-3">
      <div className="flex items-center justify-between gap-2">
        <button type="button" className="icon-btn" aria-label="Chữ trước" disabled={i === 0} onClick={() => setI(i - 1)}><ChevronLeft size={20} /></button>
        <p className="text-center text-sm text-muted">
          {i + 1}/{items.length}{item.hint && <> · <span className="text-ink">{item.hint}</span></>}
        </p>
        <button type="button" className="icon-btn" aria-label="Chữ sau" disabled={i >= items.length - 1} onClick={() => setI(i + 1)}><ChevronRight size={20} /></button>
      </div>
      <WritingCanvas key={`${i}-${item.text}`} text={item.text} />
    </div>
  );
}
