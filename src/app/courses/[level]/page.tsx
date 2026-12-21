import { Mic } from 'lucide-react';
import Link from 'next/link';
import { notFound } from 'next/navigation';
import CoursePlan from '@/components/CoursePlan';
import RefLinks from '@/components/RefLinks';
import ReviewSummary from '@/components/ReviewSummary';
import { GAPS, getPlan, LEVELS } from '@/lib/data';
import { taskKey } from '@/lib/types';

export const dynamicParams = false;
export const generateStaticParams = () => LEVELS.map((level) => ({ level }));

export default async function Course({ params }: { params: Promise<{ level: string }> }) {
  const { level } = await params;
  if (!(LEVELS as readonly string[]).includes(level)) notFound();
  const days = getPlan(level).map((d) => ({
    day: d.day, phase: d.phase, title: d.title, minutes: d.minutes, keys: d.tasks.map((t) => taskKey(level, d.day, t)),
  }));
  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold">Lộ trình {level.toUpperCase()}</h1>
      {days.length ? (
        <>
          <ReviewSummary level={level} />
          {GAPS[level] && (
            <section className="card">
              <h2 className="font-semibold">Khoá này còn thiếu gì</h2>
              <ul className="mt-1 list-disc space-y-1 pl-5 text-sm text-muted">{GAPS[level].map((g) => <li key={g}>{g}</li>)}</ul>
            </section>
          )}
          <section className="card flex flex-wrap items-center justify-between gap-3">
            <div>
              <h2 className="font-semibold">Luyện nói: nhại theo</h2>
              <p className="text-sm text-muted">Nghe mẫu, ghi âm giọng bạn rồi nghe lại để so sánh. Mỗi ngày 10–15 câu.</p>
            </div>
            <Link href={`/courses/${level}/speak`} className="btn-primary"><Mic size={18} /> Luyện nói {level.toUpperCase()}</Link>
          </section>
          <CoursePlan level={level} days={days} />
        </>
      ) : <p className="text-muted">Chưa có lộ trình học theo ngày cho cấp độ này: còn thiếu bài giảng tiếng Việt, bài đọc, bài nghe, tình huống công việc và đề thi thử.</p>}
      <RefLinks level={level} />
    </div>
  );
}
