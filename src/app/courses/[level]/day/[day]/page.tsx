import { ChevronLeft, ChevronRight } from 'lucide-react';
import Link from 'next/link';
import { notFound } from 'next/navigation';
import DayTasks, { type DayTask } from '@/components/DayTasks';
import { getKanji, getLesson, getPlan, READY } from '@/lib/data';
import { kanaList } from '@/lib/kana';
import { DAILY_SENTENCES, pickSentences, sentencesOf, type Sentence } from '@/lib/text';
import { CATEGORY_LABEL, phaseLabel, taskKey, type Block, type Day, type Task, type Word } from '@/lib/types';

export const dynamicParams = false;
export const generateStaticParams = () => READY.flatMap((level) => getPlan(level).map((d) => ({ level, day: String(d.day) })));

/** Chọn rải đều n phần tử, giống nhau giữa các lần build */
const sample = <T,>(list: T[], n: number) => (list.length <= n ? list : Array.from({ length: n }, (_, i) => list[Math.floor((i * list.length) / n)]));

/** Câu của những bài được học (hoặc ôn) trong một ngày */
const daySentences = (level: string, d: Day) => d.tasks.flatMap((t) => (t.type === 'lesson' ? [t.id] : t.type === 'review' ? t.lessons : []))
  .flatMap((id) => sentencesOf(getLesson(level, id)));

function speakTask(level: string, plan: Day[], day: Day, key: string): DayTask {
  const earlier = plan.filter((d) => d.day < day.day).flatMap((d) => daySentences(level, d));
  let items: Sentence[] = pickSentences(daySentences(level, day), earlier);
  // Những ngày đầu chỉ có bảng chữ cái thì đọc to từng chữ
  const onlyKana = !items.length;
  if (onlyKana) {
    const kana = plan.filter((d) => d.day <= day.day).reverse().flatMap((d) => d.tasks.flatMap((t) => (t.type === 'kana' ? kanaList(t.script, t.groups) : [])));
    items = kana.slice(0, DAILY_SENTENCES).map((k) => ({ text: k.char, html: k.char, vi: k.romaji }));
  }
  return { key, kind: 'speak', items, label: 'Luyện nói · nhại theo', title: `Đọc to ${items.length} ${onlyKana ? 'chữ' : 'câu'}` };
}

function resolve(level: string, plan: Day[], day: Day, task: Task): DayTask {
  const key = taskKey(level, day.day, task);
  if (task.type === 'speak') return speakTask(level, plan, day, key);
  if (task.type === 'kana') {
    return { key, kind: 'kana', task, label: 'Bảng chữ cái · Viết · Kiểm tra', title: `${task.script === 'hiragana' ? 'Hiragana' : 'Katakana'}: ${task.groups.join(', ')}` };
  }
  if (task.type === 'lesson') {
    const l = getLesson(level, task.id);
    return { key, kind: 'lesson', blocks: l.blocks, label: CATEGORY_LABEL[l.category], title: l.title };
  }
  const lessons = task.lessons.map((id) => getLesson(level, id));
  // Câu hỏi đi kèm bài nghe cần audio nên không đưa vào bài kiểm tra chữ
  const quizzes: Block[] = lessons.flatMap((l) => l.blocks.filter((b, i) => b.t === 'quiz' && !b.context && l.blocks[i - 1]?.t !== 'listen'));
  const listens = lessons.flatMap((l) => l.blocks.flatMap((b, i) => (b.t === 'listen' && l.blocks[i + 1]?.t === 'quiz' ? [[b, l.blocks[i + 1]]] : [])));
  const words: Word[] = lessons.flatMap((l) => l.blocks.flatMap((b) => (b.t === 'words' ? b.items : [])));
  return {
    key, kind: 'review', label: 'Ôn tập tổng hợp', title: task.title ?? `Kiểm tra ngày ${task.days[0]}–${task.days.at(-1)}`,
    kana: task.kana, blocks: [...sample(quizzes, 20), ...sample(listens, 3).flat()], words: sample(words, task.words ?? 24),
    kanji: getKanji(level).filter((k) => task.lessons.includes(k.lesson)),
  };
}

export default async function DayPage({ params }: { params: Promise<{ level: string; day: string }> }) {
  const { level, day: raw } = await params;
  const plan = getPlan(level);
  const day = plan.find((d) => String(d.day) === raw);
  if (!day) notFound();
  const tasks = day.tasks.map((t) => resolve(level, plan, day, t));
  return (
    <div className="space-y-6">
      <header>
        <Link href={`/courses/${level}`} className="text-sm text-muted hover:text-accent">Lộ trình {level.toUpperCase()} · {phaseLabel(level, day.phase)}</Link>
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
