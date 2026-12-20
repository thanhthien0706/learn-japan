'use client';
import { useProgress } from '@/lib/progress';

export default function ProgressTracker({ keys, label }: { keys: string[]; label?: string }) {
  const { done } = useProgress();
  const n = keys.filter((k) => done[k]).length;
  const pct = keys.length ? Math.floor((n / keys.length) * 100) : 0;
  return (
    <div>
      <div className="mb-1 flex justify-between text-xs text-muted">
        <span>{label ?? `${n}/${keys.length} mục`}</span><span>{pct}%</span>
      </div>
      <div className="h-1.5 overflow-hidden rounded-full bg-line" role="progressbar" aria-valuenow={pct} aria-valuemin={0} aria-valuemax={100} aria-label={label ?? 'Tiến độ'}>
        <div className="h-full bg-accent transition-[width]" style={{ width: `${pct}%` }} />
      </div>
    </div>
  );
}
