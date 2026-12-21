'use client';
import { CheckCircle2, ChevronDown, Circle } from 'lucide-react';
import { useEffect, useState, type ReactNode } from 'react';
import { setDone, setLast, useProgress } from '@/lib/progress';
import type { Sentence } from '@/lib/text';
import type { Block, KanaTask, Kanji, Word } from '@/lib/types';
import DailySpeak from './DailySpeak';
import KanaBoard from './KanaBoard';
import LessonView from './LessonView';
import ProgressTracker from './ProgressTracker';
import WordList from './WordList';
import WritingPractice from './WritingPractice';

export type DayTask = { key: string; title: string; label: string } & (
  | { kind: 'lesson'; blocks: Block[] }
  | { kind: 'kana'; task: KanaTask }
  | { kind: 'speak'; items: Sentence[] }
  | { kind: 'review'; blocks: Block[]; kana: KanaTask[]; words: Word[]; kanji: Kanji[] }
);

function Section({ title, children }: { title: string; children: ReactNode }) {
  return <section className="space-y-3"><h3 className="font-semibold">{title}</h3>{children}</section>;
}

function Body({ task }: { task: DayTask }) {
  const finish = () => setDone(task.key, true);
  if (task.kind === 'speak') return <DailySpeak items={task.items} onComplete={finish} />;
  if (task.kind === 'kana') return <KanaBoard task={task.task} onComplete={finish} />;
  if (task.kind === 'lesson') return <LessonView blocks={task.blocks} scoreKey={task.key} onComplete={finish} />;
  return (
    <div className="space-y-8">
      {task.kana.map((k) => <Section key={k.script + k.groups.join()} title={`Ôn ${k.script}: ${k.groups.join(', ')}`}><KanaBoard task={k} /></Section>)}
      {task.blocks.length > 0 && <Section title="Bài kiểm tra nhỏ"><LessonView blocks={task.blocks} scoreKey={task.key} onComplete={finish} /></Section>}
      {task.words.length > 0 && <Section title="Ôn từ vựng"><WordList items={task.words} /></Section>}
      {task.kanji.length > 0 && (
        <Section title="Viết lại Kanji từ trí nhớ (bấm “Ẩn chữ mẫu”)">
          <WritingPractice items={task.kanji.map((k) => ({ text: k.char, hint: `${k.hanviet} · ${k.meaning}` }))} />
        </Section>
      )}
    </div>
  );
}

export default function DayTasks({ level, day, tasks }: { level: string; day: number; tasks: DayTask[] }) {
  const { done } = useProgress();
  const [open, setOpen] = useState(0);
  useEffect(() => setLast(level, day), [level, day]);
  return (
    <div className="space-y-4">
      <ProgressTracker keys={tasks.map((t) => t.key)} />
      {tasks.map((t, i) => {
        const isDone = !!done[t.key];
        return (
          <article key={t.key} className="rounded-2xl border border-line bg-surface">
            <button type="button" className="flex w-full items-center gap-3 p-4 text-left" aria-expanded={open === i} onClick={() => setOpen(open === i ? -1 : i)}>
              {isDone ? <CheckCircle2 className="shrink-0 text-good" size={22} aria-label="Đã xong" /> : <Circle className="shrink-0 text-muted" size={22} aria-label="Chưa xong" />}
              <span className="flex-1">
                <span className="block text-xs text-muted">{t.label}</span>
                <span className="font-medium">{t.title}</span>
              </span>
              <ChevronDown size={18} className={open === i ? 'rotate-180' : ''} />
            </button>
            {open === i && (
              <div className="space-y-5 border-t border-line p-3 sm:p-5">
                <Body task={t} />
                <button type="button" className={isDone ? 'btn' : 'btn-primary'} onClick={() => setDone(t.key, !isDone)}>
                  {isDone ? 'Bỏ đánh dấu hoàn thành' : 'Đánh dấu hoàn thành'}
                </button>
              </div>
            )}
          </article>
        );
      })}
    </div>
  );
}
