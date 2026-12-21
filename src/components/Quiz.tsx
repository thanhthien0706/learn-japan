'use client';
import { Check, X } from 'lucide-react';
import type { QuizBlock } from '@/lib/types';
import Html from './Html';

export default function Quiz({ quiz, num, picked, onPick }: { quiz: QuizBlock; num: number; picked: number | undefined; onPick: (i: number) => void }) {
  const answered = picked !== undefined;
  return (
    <div className="card space-y-3">
      <p className="font-medium">Câu {num}. <Html inline html={quiz.q} /></p>
      <div className="grid gap-2 sm:grid-cols-2">
        {quiz.options.map((o, i) => {
          const state = !answered ? '' : o.correct ? 'border-good bg-good/10' : i === picked ? 'border-bad bg-bad/10' : 'opacity-60';
          return (
            <button type="button" key={i} disabled={answered} onClick={() => onPick(i)}
              className={`flex items-center gap-2 rounded-lg border border-line px-3 py-2 text-left enabled:hover:border-accent ${state}`}>
              <span className="text-muted">{i + 1}</span>
              <span className="flex-1" dangerouslySetInnerHTML={{ __html: o.html }} />
              {answered && o.correct && <Check size={16} className="text-good" aria-label="Đáp án đúng" />}
              {answered && !o.correct && i === picked && <X size={16} className="text-bad" aria-label="Sai" />}
            </button>
          );
        })}
      </div>
      {answered && quiz.explain && <p className="rounded-lg bg-bg p-3 text-sm" aria-live="polite"><Html inline html={quiz.explain} /></p>}
    </div>
  );
}
