'use client';
import { Layers } from 'lucide-react';
import Link from 'next/link';
import { useDeck } from '@/lib/deck';
import { useProgress } from '@/lib/progress';

export default function ReviewSummary({ level, showLevel = false }: { level: string; showLevel?: boolean }) {
  const state = useDeck(level, useProgress());
  return (
    <section className="card flex flex-wrap items-center justify-between gap-3">
      <div>
        <h2 className="font-semibold">Ôn tập ngắt quãng{showLevel && ` · ${level.toUpperCase()}`}</h2>
        <p className="text-sm text-muted">
          {!state.ready ? (state.error ? 'Không tải được thẻ. Kiểm tra thư mục “public” rồi tải lại trang.' : 'Đang tải…')
            : state.queue.length ? `Ôn hôm nay: ${state.queue.length} thẻ. Nên ôn xong rồi mới học bài mới.`
            : state.deck.size ? 'Hôm nay không còn thẻ nào đến hạn.' : 'Hoàn thành bài đầu tiên để có thẻ ôn.'}
        </p>
      </div>
      {state.ready && state.queue.length > 0 && (
        <Link href={`/courses/${level}/review`} className="btn-primary"><Layers size={18} /> Ôn ngay</Link>
      )}
    </section>
  );
}
