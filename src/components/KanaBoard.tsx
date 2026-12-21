'use client';
import { useRef, useState } from 'react';
import { kanaList, KANA_NOTES, type Kana } from '@/lib/kana';
import { speak } from '@/lib/speak';
import type { KanaTask } from '@/lib/types';
import WritingPractice from './WritingPractice';

const shuffle = <T,>(list: T[]) => {
  const a = [...list];
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
};

/** Trắc nghiệm đọc chữ: trả lời hết các chữ trong nhóm */
function KanaQuiz({ list, onComplete }: { list: Kana[]; onComplete?: () => void }) {
  const [deck, setDeck] = useState<Kana[] | null>(null);
  const [options, setOptions] = useState<string[]>([]);
  const [pos, setPos] = useState(0);
  const [picked, setPicked] = useState<string | null>(null);
  const [right, setRight] = useState(0);

  const makeOptions = (k: Kana) => {
    const others = shuffle([...new Set(list.map((x) => x.romaji))].filter((r) => r !== k.romaji)).slice(0, 3);
    setOptions(shuffle([k.romaji, ...others]));
  };
  const start = () => {
    const d = shuffle(list);
    setDeck(d); setPos(0); setRight(0); setPicked(null); makeOptions(d[0]);
  };
  if (!deck) return <button type="button" className="btn-primary" onClick={start}>Kiểm tra {list.length} chữ</button>;
  if (pos >= deck.length) {
    return (
      <div className="card space-y-2 text-center">
        <p>Đúng {right}/{deck.length} chữ.</p>
        <button type="button" className="btn" onClick={start}>Làm lại</button>
      </div>
    );
  }
  const k = deck[pos];
  const choose = (r: string) => {
    setPicked(r);
    if (r === k.romaji) setRight(right + 1);
  };
  const next = () => {
    setPicked(null);
    setPos(pos + 1);
    if (pos + 1 < deck.length) makeOptions(deck[pos + 1]);
    else onComplete?.();
  };
  return (
    <div className="card space-y-3 text-center">
      <p className="text-sm text-muted">{pos + 1}/{deck.length}</p>
      <p lang="ja" className="kaisho text-7xl">{k.char}</p>
      <div className="grid grid-cols-2 gap-2 sm:grid-cols-4">
        {options.map((r) => (
          <button type="button" key={r} disabled={picked !== null} onClick={() => choose(r)}
            className={`rounded-lg border border-line py-2 ${picked !== null && r === k.romaji ? 'border-good bg-good/10' : picked === r ? 'border-bad bg-bad/10' : ''}`}>{r}</button>
        ))}
      </div>
      {picked !== null && <button type="button" className="btn-primary" onClick={next}>Tiếp</button>}
    </div>
  );
}

export default function KanaBoard({ task, onComplete }: { task: KanaTask; onComplete?: () => void }) {
  const list = kanaList(task.script, task.groups);
  const [selected, setSelected] = useState(0);
  const pad = useRef<HTMLDivElement>(null);
  const choose = (i: number) => {
    setSelected(i);
    speak(list[i].char);
    // Màn hẹp: bảng viết nằm dưới bảng chữ nên cuộn tới cho thấy
    if (!window.matchMedia('(min-width: 1024px)').matches) pad.current?.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
  };
  return (
    <div className="space-y-4">
      {task.groups.flatMap((g) => KANA_NOTES[g] ?? []).map((n) => <p key={n} className="text-sm">{n}</p>)}
      <div className="grid items-start gap-4 lg:grid-cols-2">
        <div className="grid grid-cols-5 gap-2">
          {list.map((k, i) => (
            <button type="button" key={k.char} onClick={() => choose(i)} aria-pressed={i === selected}
              className="rounded-lg border border-line bg-surface py-2 hover:border-accent aria-pressed:border-accent aria-pressed:bg-accent/10">
              <span lang="ja" className="block text-2xl sm:text-3xl">{k.char}</span>
              <span className="text-xs text-muted">{k.romaji}</span>
            </button>
          ))}
        </div>
        <div className="space-y-3">
          <div ref={pad} className="scroll-mt-20 space-y-3">
            <h3 className="font-semibold">Tập viết</h3>
            <WritingPractice items={list.map((k) => ({ text: k.char, hint: k.romaji }))} index={selected} onIndexChange={setSelected} />
          </div>
          <h3 className="font-semibold">Kiểm tra nhanh</h3>
          <KanaQuiz list={list} onComplete={onComplete} />
        </div>
      </div>
    </div>
  );
}
