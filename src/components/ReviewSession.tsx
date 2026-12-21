'use client';
import { Check, RotateCcw } from 'lucide-react';
import Link from 'next/link';
import { useCallback, useEffect, useState } from 'react';
import { useDeck, type Card } from '@/lib/deck';
import { gradeCard, useProgress } from '@/lib/progress';
import Html from './Html';
import ListenCard from './ListenCard';
import Quiz from './Quiz';
import Say from './Say';
import WritingCanvas from './WritingCanvas';

const KIND: Record<Card['kind'], string> = {
  kana: 'Kana · đọc là gì?', word: 'Từ vựng · đọc và nghĩa?', kanji: 'Kanji · âm Hán Việt, nghĩa, cách đọc?',
  write: 'Kanji · hãy viết chữ này', quiz: 'Câu từng làm sai',
};

function Front({ card }: { card: Exclude<Card, { kind: 'quiz' }> }) {
  if (card.kind === 'write') {
    const k = card.kanji;
    return (
      <div>
        <p className="text-2xl"><span className="font-semibold text-accent">{k.hanviet}</span> · {k.meaning}</p>
        <p lang="ja" className="text-muted">{[...k.on, ...k.kun].join('、')}</p>
      </div>
    );
  }
  const text = card.kind === 'kana' ? card.kana.char : card.kind === 'word' ? card.word.word : card.kanji.char;
  return <p lang="ja" className={card.kind === 'word' ? 'text-4xl' : 'kaisho text-7xl'}>{text}</p>;
}

function Back({ card }: { card: Exclude<Card, { kind: 'quiz' }> }) {
  if (card.kind === 'kana') return <div className="flex items-center justify-center gap-2 text-2xl">{card.kana.romaji}<Say text={card.kana.char} /></div>;
  if (card.kind === 'word') {
    const w = card.word;
    return (
      <div className="space-y-2">
        <div className="flex items-center justify-center gap-2 text-2xl"><span lang="ja"><Html inline html={w.jp} /></span><Say text={w.reading || w.word} /></div>
        {w.reading && w.reading !== w.word && <p lang="ja" className="text-muted">{w.reading}</p>}
        <p className="text-lg">{w.hanviet && <span className="mr-2 text-sm font-semibold text-accent">{w.hanviet}</span>}{w.meaning}</p>
        {w.example && <div className="text-sm"><p lang="ja"><Html inline html={w.example} /></p><p className="text-muted">{w.exampleVi}</p></div>}
      </div>
    );
  }
  const k = card.kanji;
  return (
    <div className="space-y-1">
      <p lang="ja" className="kaisho text-5xl">{k.char}</p>
      <p className="text-lg"><span className="font-semibold text-accent">{k.hanviet}</span> · {k.meaning}</p>
      <p className="text-sm">On: <span lang="ja">{k.on.join('、') || 'không dùng'}</span> · Kun: <span lang="ja">{k.kun.join('、') || 'không dùng'}</span></p>
    </div>
  );
}

function Flashcard({ card, onGrade }: { card: Exclude<Card, { kind: 'quiz' }>; onGrade: (ok: boolean) => void }) {
  const [open, setOpen] = useState(false);
  useEffect(() => {
    // Phím tắt: cách = lật, 1 = quên, 2 = nhớ
    const onKey = (e: KeyboardEvent) => {
      if (e.repeat || e.metaKey || e.ctrlKey || e.altKey || (e.target as HTMLElement).closest('button, a, input')) return;
      if (!open && e.key === ' ') { e.preventDefault(); setOpen(true); }
      if (open && (e.key === '1' || e.key === '2')) onGrade(e.key === '2');
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [open, onGrade]);
  return (
    <div className="card space-y-4 !p-6 text-center">
      <Front card={card} />
      {card.kind === 'write' && <WritingCanvas text={card.kanji.char} recall={{ reveal: open }} />}
      {open ? (
        <>
          <div className="border-t border-line pt-4"><Back card={card} /></div>
          <div className="flex justify-center gap-3">
            <button type="button" className="btn !px-6 !py-2" onClick={() => onGrade(false)}><RotateCcw size={16} /> Quên</button>
            <button type="button" className="btn-primary !px-6" onClick={() => onGrade(true)}><Check size={18} /> Nhớ</button>
          </div>
        </>
      ) : (
        <button type="button" className="btn-primary" onClick={() => setOpen(true)}>Lật thẻ</button>
      )}
    </div>
  );
}

function QuizCard({ card, onGrade }: { card: Extract<Card, { kind: 'quiz' }>; onGrade: (ok: boolean) => void }) {
  const [picked, setPicked] = useState<number>();
  const { quiz, listen } = card.item;
  return (
    <div className="space-y-3">
      {listen && <ListenCard block={{ ...listen, title: 'Nghe rồi trả lời' }} />}
      <Quiz quiz={quiz} num={1} picked={picked} onPick={setPicked} />
      {picked !== undefined && <button type="button" className="btn-primary" onClick={() => onGrade(quiz.options[picked].correct)}>Tiếp</button>}
    </div>
  );
}

export default function ReviewSession({ level }: { level: string }) {
  const progress = useProgress();
  const state = useDeck(level, progress);
  const [turn, setTurn] = useState(0);
  /** thẻ vừa quên được đẩy lùi vài lượt thay vì hiện lại ngay */
  const [later, setLater] = useState<{ id: string; at: number }[]>([]);
  const queue = state.ready ? state.queue : [];
  const waiting = new Set(later.filter((l) => l.at > turn).map((l) => l.id));
  const id = queue.find((q) => !waiting.has(q)) ?? queue[0];
  const card = state.ready && id ? state.deck.get(id) : undefined;

  const onGrade = useCallback((ok: boolean) => {
    if (!id) return;
    gradeCard(id, ok);
    setLater((l) => [...l.filter((x) => x.id !== id), ...(ok ? [] : [{ id, at: turn + 4 }])]);
    setTurn((t) => t + 1);
  }, [id, turn]);

  if (!state.ready) return <p className="text-muted">{state.error ? 'Không tải được thẻ. Kiểm tra thư mục “public” rồi tải lại trang.' : 'Đang tải thẻ…'}</p>;
  if (!card) {
    return (
      <div className="card space-y-3 text-center">
        <p className="text-lg font-semibold">{state.deck.size ? 'Xong phần ôn hôm nay.' : 'Chưa có thẻ nào.'}</p>
        <p className="text-sm text-muted">
          {state.deck.size ? `${state.deck.size} thẻ đang được theo dõi.` : 'Hoàn thành một bài trong lộ trình, thẻ của bài đó sẽ xuất hiện ở đây.'}
        </p>
        <Link href="/" className="btn">Về trang chủ</Link>
      </div>
    );
  }
  return (
    <div className="mx-auto max-w-xl space-y-3">
      <p className="flex justify-between text-sm text-muted" aria-live="polite"><span>{KIND[card.kind]}</span><span>Còn {queue.length} thẻ</span></p>
      {card.kind === 'quiz'
        ? <QuizCard key={`${id}-${turn}`} card={card} onGrade={onGrade} />
        : <Flashcard key={`${id}-${turn}`} card={card} onGrade={onGrade} />}
    </div>
  );
}
