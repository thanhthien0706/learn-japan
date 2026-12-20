import { ChevronLeft, ChevronRight } from 'lucide-react';
import Link from 'next/link';
import { notFound } from 'next/navigation';
import DayTasks, { type DayTask } from '@/components/DayTasks';
import { getKanji, getLesson, getPlan, READY } from '@/lib/data';
import { CATEGORY_LABEL, PHASE_LABEL, taskKey, type Block, type Task, type Word } from '@/lib/types';

export const dynamicParams = false;
export const generateStaticParams = () => READY.flatMap((level) => getPlan(level).map((d) => ({ level, day: String(d.day) })));

/** Chọn rải đều n phần tử, giống nhau giữa các lần build */
const sample = <T,>(list: T[], n: number) => (list.length <= n ? list : Array.from({ length: n }, (_, i) => list[Math.floor((i * list.length) / n)]));

function resolve(level: string, day: number, task: Task): DayTask {
  const key = taskKey(level, day, task);
  if (task.type === 'kana') {
    return { key, kind: 'kana', task, label: 'Bảng chữ cái · Viết · Kiểm tra', title: `${task.script === 'hiragana' ? 'Hiragana' : 'Katakana'}: ${task.groups.join(', ')}` };
  }
  if (task.type === 'lesson') {
    const l = getLesson(level, task.id);
    return { key, kind: 'lesson', blocks: l.blocks, label: CATEGORY_LABEL[l.category], title: l.title };
  }
  const lessons = task.lessons.map((id) => getLesson(level, id));
  // Câu hỏi đi kèm bài nghe cần audio nên không đưa vào bài kiểm tra chữ
  const quizzes: Block[] = lessons.flatMap((l) => l.blocks.filter((b, i) => b.t === 'quiz' && l.blocks[i - 1]?.t !== 'listen'));
  const listens = lessons.flatMap((l) => l.blocks.flatMap((b, i) => (b.t === 'listen' && l.blocks[i + 1]?.t === 'quiz' ? [[b, l.blocks[i + 1]]] : [])));
  const words: Word[] = lessons.flatMap((l) => l.blocks.flatMap((b) => (b.t === 'words' ? b.items : [])));
  return {
    key, kind: 'review', label: 'Ôn tập tổng hợp', title: `Kiểm tra ngày ${task.days[0]}–${task.days.at(-1)}`,
    kana: task.kana, blocks: [...sample(quizzes, 20), ...sample(listens, 3).flat()], words: sample(words, 24),
    kanji: getKanji(level).filter((k) => task.lessons.includes(k.lesson)),
  };
}

export default async function DayPage({ params }: { params: Promise<{ level: string; day: string }> }) {
  const { level, day: raw } = await params;
  const plan = getPlan(level);
  const day = plan.find((d) => String(d.day) === raw);
  if (!day) notFound();
  const tasks = day.tasks.map((t) => resolve(level, day.day, t));
  return (
    <div className="space-y-6">
      <header>
        <Link href={`/courses/${level}`} className="text-sm text-muted hover:text-accent">Lộ trình {level.toUpperCase()} · {PHASE_LABEL[day.phase]}</Link>
        <h1 className="mt-1 text-2xl font-bold">Ngày {day.day}: {day.title}</h1>
        <p className="text-sm text-muted">Khoảng {day.minutes} phút · {tasks.length} nhiệm vụ. Làm hết câu hỏi hoặc bấm “Đánh dấu hoàn thành”.</p>
      </header>
      <DayTasks key={day.day} level={level} day={day.day} tasks={tasks} />
      <nav className="flex justify-between" aria-label="Chuyển ngày">
        {day.day > 1 ? <Link className="btn" href={`/courses/${level}/day/${day.day - 1}`}><ChevronLeft size={16} /> Ngày {day.day - 1}</Link> : <span />}
        {day.day < plan.length && <Link className="btn" href={`/courses/${level}/day/${day.day + 1}`}>Ngày {day.day + 1} <ChevronRight size={16} /></Link>}
      </nav>
    </div>
  );
}
