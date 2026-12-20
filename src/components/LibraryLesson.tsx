'use client';
import { setDone, useProgress } from '@/lib/progress';
import type { Block } from '@/lib/types';
import LessonView from './LessonView';

export default function LibraryLesson({ doneKey, blocks }: { doneKey: string; blocks: Block[] }) {
  const isDone = !!useProgress().done[doneKey];
  return (
    <div className="space-y-5">
      <LessonView blocks={blocks} scoreKey={doneKey} onComplete={() => setDone(doneKey, true)} />
      <button type="button" className={isDone ? 'btn' : 'btn-primary'} onClick={() => setDone(doneKey, !isDone)}>
        {isDone ? 'Bỏ đánh dấu hoàn thành' : 'Đánh dấu hoàn thành'}
      </button>
    </div>
  );
}
