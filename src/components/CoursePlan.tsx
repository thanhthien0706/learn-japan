'use client';
import { CheckCircle2 } from 'lucide-react';
import Link from 'next/link';
import { useProgress } from '@/lib/progress';
import { phaseLabel, type Day } from '@/lib/types';
import ProgressTracker from './ProgressTracker';

export type DaySummary = Pick<Day, 'day' | 'phase' | 'title' | 'minutes'> & { keys: string[] };

export default function CoursePlan({ level, days }: { level: string; days: DaySummary[] }) {
  const { done } = useProgress();
  return (
    <div className="space-y-8">
      <ProgressTracker keys={[...new Set(days.flatMap((d) => d.keys))]} label={`Toàn khoá ${level.toUpperCase()}`} />
      {(['kana', 'core', 'exam'] as Day['phase'][]).filter((phase) => days.some((d) => d.phase === phase)).map((phase) => (
        <section key={phase}>
          <h2 className="mb-3 text-lg font-semibold">{phaseLabel(level, phase)}</h2>
          <ol className="grid gap-2 sm:grid-cols-2 lg:grid-cols-3">
            {days.filter((d) => d.phase === phase).map((d) => {
              const n = d.keys.filter((k) => done[k]).length;
              return (
                <li key={d.day}>
                  <Link href={`/courses/${level}/day/${d.day}`} className="flex h-full gap-3 rounded-xl border border-line bg-surface p-3 hover:border-accent">
                    <span className="flex-1">
                      <span className="block text-xs text-muted">Ngày {d.day} · khoảng {d.minutes} phút</span>
                      <span className="line-clamp-2 text-sm font-medium">{d.title}</span>
                    </span>
                    {n === d.keys.length
                      ? <CheckCircle2 size={20} className="shrink-0 text-good" aria-label="Đã hoàn thành" />
                      : n > 0 && <span className="text-xs text-accent">{n}/{d.keys.length}</span>}
                  </Link>
                </li>
              );
            })}
          </ol>
        </section>
      ))}
    </div>
  );
}
