import Link from 'next/link';
import { refCounts } from '@/lib/ref';

/** Lối vào danh sách tra cứu của một cấp */
export default function RefLinks({ level }: { level: string }) {
  return (
    <section className="card space-y-2">
      <h2 className="font-semibold">Tra cứu {level.toUpperCase()}</h2>
      <p className="text-sm text-muted">Danh sách từ vựng, Kanji và ngữ pháp để đối chiếu, không thuộc lộ trình ngày. Phần lớn nghĩa còn bằng tiếng Anh.</p>
      <div className="flex flex-wrap gap-2">
        {refCounts(level).map((r) => (
          <Link key={r.kind} href={`/courses/${level}/ref/${r.kind}`} className="btn">{r.label} ({r.count.toLocaleString('vi-VN')})</Link>
        ))}
      </div>
    </section>
  );
}
