'use client';
import { useState } from 'react';
import { addMissed, setScore, useProgress } from '@/lib/progress';
import type { Block } from '@/lib/types';
import ExamView from './ExamView';
import Html from './Html';
import KanjiList from './KanjiList';
import ListenCard from './ListenCard';
import Quiz from './Quiz';
import WordList from './WordList';

type Props = { blocks: Block[]; scoreKey: string; onComplete?: () => void };

/** Đề thi đầy đủ có các phần bấm giờ, còn lại là bài luyện chấm ngay từng câu */
export default function LessonView(props: Props) {
  return props.blocks.some((b) => b.t === 'section') ? <ExamView {...props} /> : <Practice {...props} />;
}

/** Hiển thị các khối của một bài theo đúng thứ tự tài liệu. Làm hết câu hỏi thì gọi onComplete. */
function Practice({ blocks, scoreKey, onComplete }: Props) {
  const [answers, setAnswers] = useState<Record<number, number>>({});
  const best = useProgress().scores[scoreKey];
  const quizzes = blocks.flatMap((b, i) => (b.t === 'quiz' ? [i] : []));
  const answered = Object.keys(answers).length;
  const correct = Object.entries(answers).filter(([i, pick]) => {
    const b = blocks[Number(i)];
    return b.t === 'quiz' && b.options[pick].correct;
  }).length;

  const pick = (i: number, choice: number) => {
    const quiz = blocks[i];
    if (quiz.t === 'quiz' && !quiz.options[choice].correct) addMissed(`${scoreKey.split(':')[0]}:q:${quiz.id}`);
    const next = { ...answers, [i]: choice };
    setAnswers(next);
    if (Object.keys(next).length === quizzes.length) {
      const right = Object.entries(next).filter(([n, c]) => {
        const b = blocks[Number(n)];
        return b.t === 'quiz' && b.options[c].correct;
      }).length;
      setScore(scoreKey, right, quizzes.length);
      onComplete?.();
    }
  };

  return (
    <div className="space-y-5">
      {best && <p className="text-sm text-muted">Lần làm đủ câu gần nhất: {best.correct}/{best.total} câu đúng.</p>}
      {blocks.map((b, i) => {
        if (b.t === 'html') return <Html key={i} html={b.html} />;
        if (b.t === 'quiz') return <Quiz key={i} quiz={b} num={quizzes.indexOf(i) + 1} picked={answers[i]} onPick={(c) => pick(i, c)} />;
        if (b.t === 'listen') return <ListenCard key={i} block={b} />;
        if (b.t === 'words') return <WordList key={i} items={b.items} />;
        if (b.t === 'kanji') return <KanjiList key={i} items={b.items} />;
        return null;
      })}
      {quizzes.length > 0 && answered > 0 && (
        <div className="card flex flex-wrap items-center justify-between gap-2" aria-live="polite">
          <span>Đúng {correct}/{answered} · đã làm {answered}/{quizzes.length} câu</span>
          <button type="button" className="btn" onClick={() => setAnswers({})}>Làm lại</button>
        </div>
      )}
    </div>
  );
}
