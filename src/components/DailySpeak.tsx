'use client';
import { Check, ChevronLeft, ChevronRight } from 'lucide-react';
import { useState } from 'react';
import type { Sentence } from '@/lib/text';
import ShadowPanel from './ShadowPanel';

/** Nhiệm vụ luyện nói trong ngày: ghi âm đủ mọi câu thì tự đánh dấu hoàn thành */
export default function DailySpeak({ items, onComplete }: { items: Sentence[]; onComplete: () => void }) {
  const [index, setIndex] = useState(0);
  const [recorded, setRecorded] = useState<ReadonlySet<number>>(new Set());
  const current = items[index];

  const record = () => {
    const next = new Set(recorded).add(index);
    setRecorded(next);
    if (next.size === items.length) onComplete();
  };

  return (
    <div className="space-y-4">
      <p className="text-sm text-muted">Nghe mẫu, đọc to và ghi âm từng câu. Ghi đủ {items.length} câu thì nhiệm vụ tự được đánh dấu hoàn thành. Không dùng được micro thì đọc to rồi bấm “Đánh dấu hoàn thành”.</p>
      <div className="flex items-center justify-between gap-2">
        <button type="button" className="btn" disabled={index === 0} onClick={() => setIndex(index - 1)}><ChevronLeft size={16} /> Trước</button>
        <span className="flex items-center gap-1 text-sm text-muted" role="status">
          Câu {index + 1} / {items.length} · đã ghi {recorded.size}
          {recorded.has(index) && <Check size={16} className="text-good" aria-label="Câu này đã ghi" />}
        </span>
        <button type="button" className="btn" disabled={index >= items.length - 1} onClick={() => setIndex(index + 1)}>Sau <ChevronRight size={16} /></button>
      </div>
      <ShadowPanel key={index} text={current.text} html={current.html} vi={current.vi} onRecorded={record} />
    </div>
  );
}
