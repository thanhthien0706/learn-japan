'use client';
import { ChevronLeft, ChevronRight, Mic, Shuffle } from 'lucide-react';
import { useEffect, useMemo, useState } from 'react';
import { useProgress } from '@/lib/progress';
import { plainJa, spoken } from '@/lib/text';
import type { Cards, ListenBlock } from '@/lib/types';
import AudioPlayer from './AudioPlayer';
import Html from './Html';
import RecorderBar from './RecorderBar';
import ShadowPanel from './ShadowPanel';

type Sentence = { text: string; html: string; vi: string };
type Mode = 'sentence' | 'dialogue';

function Dialogue({ block, onRecorded }: { block: ListenBlock; onRecorded: () => void }) {
  const [line, setLine] = useState<number | null>(null);
  const [showVi, setShowVi] = useState(false);
  return (
    <div className="card space-y-4">
      <h2 className="font-semibold">{block.title}</h2>
      {block.situation && <Html html={block.situation} className="text-sm text-muted" />}
      <AudioPlayer src={block.audio} />
      <p className="text-sm text-muted">Nghe bản gốc (đặt điểm A và B để lặp một câu), rồi bấm micro cạnh từng câu để nhại theo. Muốn đọc cả đoạn thì ghi âm ở cuối trang.</p>
      <ul lang="ja" className="space-y-3">
        {block.lines.map((l, i) => (
          <li key={i} className="space-y-2">
            <div className="flex items-start gap-2">
              <span className="flex-1 leading-loose"><Html inline html={l} /></span>
              <button type="button" className="icon-btn" aria-label={`Nhại theo câu ${i + 1}`} aria-expanded={line === i} onClick={() => setLine(line === i ? null : i)}><Mic size={18} /></button>
            </div>
            {line === i && <div className="rounded-lg bg-bg p-3"><ShadowPanel key={i} text={spoken(l)} onRecorded={onRecorded} /></div>}
          </li>
        ))}
      </ul>
      <div className="space-y-2 border-t border-line pt-3">
        <h3 className="text-sm font-semibold">Đọc cả đoạn</h3>
        <RecorderBar onDone={onRecorded} />
      </div>
      <div>
        <button type="button" className="btn" aria-expanded={showVi} onClick={() => setShowVi(!showVi)}>{showVi ? 'Ẩn bản dịch' : 'Hiện bản dịch'}</button>
        {showVi && <ul className="mt-2 space-y-1 text-sm text-muted">{block.vi.map((v, i) => <li key={i}><Html inline html={v} /></li>)}</ul>}
      </div>
    </div>
  );
}

/** Phiên luyện nói: nhại theo câu ví dụ hoặc hội thoại nghe của các bài đã học */
export default function ShadowSession({ level }: { level: string }) {
  const progress = useProgress();
  const [cards, setCards] = useState<Cards | null>(null);
  const [error, setError] = useState(false);
  const [mode, setMode] = useState<Mode>('sentence');
  const [learnedOnly, setLearnedOnly] = useState(true);
  const [index, setIndex] = useState(0);
  const [count, setCount] = useState(0);

  useEffect(() => {
    let alive = true;
    fetch(`/${level}/cards.json`)
      .then((r) => (r.ok ? r.json() : Promise.reject(new Error(String(r.status)))))
      .then((c: Cards) => alive && setCards(c))
      .catch(() => alive && setError(true));
    return () => { alive = false; };
  }, [level]);

  const learned = useMemo(() => {
    const prefix = `${level}:lesson:`;
    return new Set(Object.keys(progress.done).filter((k) => k.startsWith(prefix)).map((k) => k.slice(prefix.length)));
  }, [progress.done, level]);

  const sentences = useMemo(() => {
    const seen = new Set<string>();
    const out: { s: Sentence; ok: boolean }[] = [];
    for (const w of cards?.words ?? []) {
      const text = plainJa(w.example);
      if (text.length < 4 || seen.has(text)) continue;
      seen.add(text);
      out.push({ s: { text, html: w.example, vi: w.exampleVi }, ok: w.lessons.some((l) => learned.has(l)) });
    }
    return out;
  }, [cards, learned]);

  const dialogues = useMemo(() => {
    const seen = new Set<string>();
    const out: { b: ListenBlock; ok: boolean }[] = [];
    for (const q of cards?.quizzes ?? []) {
      if (!q.listen || seen.has(q.listen.audio)) continue;
      seen.add(q.listen.audio);
      out.push({ b: q.listen, ok: learned.has(q.lesson) });
    }
    return out;
  }, [cards, learned]);

  const list = mode === 'sentence' ? sentences : dialogues;
  const items = learnedOnly ? list.filter((x) => x.ok) : list;
  const i = Math.min(index, Math.max(items.length - 1, 0));
  const current = items[i];
  const onRecorded = () => setCount((n) => n + 1);

  const choose = (m: Mode) => { setMode(m); setIndex(0); };

  if (error) return <p className="text-bad">Không tải được dữ liệu. Kiểm tra thư mục “public” rồi tải lại trang.</p>;
  if (!cards) return <p className="text-muted">Đang tải…</p>;
  return (
    <div className="space-y-5">
      <div className="flex flex-wrap items-center gap-2">
        <button type="button" className="chip" aria-pressed={mode === 'sentence'} onClick={() => choose('sentence')}>Câu ví dụ ({sentences.filter((x) => !learnedOnly || x.ok).length})</button>
        <button type="button" className="chip" aria-pressed={mode === 'dialogue'} onClick={() => choose('dialogue')}>Hội thoại nghe ({dialogues.filter((x) => !learnedOnly || x.ok).length})</button>
        <button type="button" className="chip ml-auto" aria-pressed={learnedOnly} onClick={() => { setLearnedOnly(!learnedOnly); setIndex(0); }}>Chỉ bài đã học</button>
      </div>
      <p className="text-sm text-muted" role="status">Buổi này bạn đã ghi âm {count} lần.</p>

      {!current ? (
        <div className="card space-y-3">
          <p>{learnedOnly ? 'Bạn chưa hoàn thành bài nào có nội dung phù hợp để nhại theo.' : 'Không có nội dung.'}</p>
          {learnedOnly && <button type="button" className="btn" onClick={() => setLearnedOnly(false)}>Luyện với tất cả các bài</button>}
        </div>
      ) : (
        <>
          <div className="flex items-center justify-between gap-2">
            <button type="button" className="btn" disabled={i === 0} onClick={() => setIndex(i - 1)}><ChevronLeft size={16} /> Trước</button>
            <span className="text-sm text-muted">{mode === 'sentence' ? 'Câu' : 'Bài'} {i + 1} / {items.length}</span>
            <div className="flex gap-2">
              <button type="button" className="btn" aria-label="Chọn ngẫu nhiên" title="Ngẫu nhiên" onClick={() => setIndex(Math.floor(Math.random() * items.length))}><Shuffle size={16} /></button>
              <button type="button" className="btn" disabled={i >= items.length - 1} onClick={() => setIndex(i + 1)}>Sau <ChevronRight size={16} /></button>
            </div>
          </div>
          {'s' in current
            ? <div className="card"><ShadowPanel key={current.s.text} text={current.s.text} html={current.s.html} vi={current.s.vi} onRecorded={onRecorded} /></div>
            : <Dialogue key={current.b.audio} block={current.b} onRecorded={onRecorded} />}
        </>
      )}
    </div>
  );
}
