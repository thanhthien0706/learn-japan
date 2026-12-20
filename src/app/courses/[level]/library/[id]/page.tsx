import { notFound } from 'next/navigation';
import LibraryLesson from '@/components/LibraryLesson';
import { getIndex, getLesson, READY } from '@/lib/data';
import { CATEGORY_LABEL } from '@/lib/types';

export const dynamicParams = false;
export const generateStaticParams = () => READY.flatMap((level) => getIndex(level).map((l) => ({ level, id: l.id })));

export default async function LessonPage({ params }: { params: Promise<{ level: string; id: string }> }) {
  const { level, id } = await params;
  if (!getIndex(level).some((l) => l.id === id)) notFound();
  const lesson = getLesson(level, id);
  return (
    <article className="space-y-5">
      <header>
        <p className="text-sm text-muted">{CATEGORY_LABEL[lesson.category]}</p>
        <h1 className="text-2xl font-bold">{lesson.title}</h1>
      </header>
      <LibraryLesson key={id} doneKey={`${level}:lesson:${id}`} blocks={lesson.blocks} />
    </article>
  );
}
