'use client';
import { Clock, Play, Volume2 } from 'lucide-react';
import { useEffect, useRef, useState } from 'react';
import { addMissed, setScore, useProgress } from '@/lib/progress';
import type { Block, ListenBlock, QuizBlock, ScoreKey } from '@/lib/types';
import Html from './Html';
import ListenCard from './ListenCard';
import Quiz from './Quiz';

type Attempt = {
  stage: number;
  phase: 'ready' | 'run' | 'done';
  deadline: number;
  answers: Record<number, number>;
  played: number[];
};
const NEW: Attempt = { stage: 0, phase: 'ready', deadline: 0, answers: {}, played: [] };

// Điểm quy đổi tối đa, điểm liệt và điểm đỗ của JLPT. N5, N4 gộp Đọc hiểu vào Kiến thức ngôn ngữ; N3 tính riêng.
const LISTEN = { key: 'listen' as ScoreKey, label: 'Nghe hiểu', max: 60, min: 19 };
const BASIC = [{ key: 'lang' as ScoreKey, label: 'Kiến thức ngôn ngữ và Đọc hiểu', max: 120, min: 38 }, LISTEN];
const SPLIT = [{ key: 'lang' as ScoreKey, label: 'Kiến thức ngôn ngữ', max: 60, min: 19 }, { key: 'read' as ScoreKey, label: 'Đọc hiểu', max: 60, min: 19 }, LISTEN];
const EXAM: Record<string, { pass: number; scores: typeof BASIC }> = { n5: { pass: 80, scores: BASIC }, n4: { pass: 90, scores: BASIC }, n3: { pass: 95, scores: SPLIT } };

type Section = { title: string; minutes: number; score: ScoreKey; items: { b: Block; i: number }[] };

function split(blocks: Block[]) {
  const intro: Block[] = [];
  const sections: Section[] = [];
  blocks.forEach((b, i) => {
    if (b.t === 'section') sections.push({ title: b.title, minutes: b.minutes, score: b.score, items: [] });
    else if (sections.length) sections[sections.length - 1].items.push({ b, i });
    else intro.push(b);
  });
  return { intro, sections };
}

const storeKey = (scoreKey: string) => `nihongo-exam-v1:${scoreKey}`;

function loadAttempt(scoreKey: string): Attempt {
  try {
    const v = JSON.parse(localStorage.getItem(storeKey(scoreKey)) ?? 'null') as Attempt | null;
    if (v && Number.isInteger(v.stage) && ['ready', 'run', 'done'].includes(v.phase) && v.answers && Array.isArray(v.played)) return v;
  } catch { /* dữ liệu hỏng thì làm lại từ đầu */ }
  return NEW;
}

/** Nghe đúng một lần như khi thi thật: không tua, không dừng */
function OnceAudio({ src, done, onDone }: { src: string; done: boolean; onDone: () => void }) {
  const ref = useRef<HTMLAudioElement>(null);
  const [playing, setPlaying] = useState(false);
  const [error, setError] = useState(false);
  const play = () => {
    document.querySelectorAll('audio').forEach((x) => x.pause());
    setError(false);
    const el = ref.current!;
    el.load();
    el.play().catch(() => setError(true));
  };
  return (
    <div className="flex flex-wrap items-center gap-3">
      <audio ref={ref} src={src} preload="none" onPlay={() => setPlaying(true)} onPause={() => setPlaying(false)}
        onEnded={onDone} onError={() => setError(true)} />
      <button type="button" className="btn-primary" disabled={done || playing} onClick={play}>
        {playing ? <Volume2 size={18} /> : <Play size={18} />} {done ? 'Đã nghe' : playing ? 'Đang phát…' : 'Nghe (1 lần)'}
      </button>
      {error && <span className="text-sm text-bad">Không phát được file âm thanh. Hãy chạy <code>npm run data</code> (N5), <code>npm run data -- n4</code> hoặc <code>npm run data -- n3</code>.</span>}
    </div>
  );
}

/** Câu hỏi trong lúc thi: đổi đáp án được, chưa báo đúng sai */
function ExamQuestion({ quiz, num, listen, picked, onPick }: {
  quiz: QuizBlock; num: number; listen: ListenBlock | null; picked: number | undefined; onPick: (i: number) => void;
}) {
  // 発話表現 và 即時応答: đề thật chỉ đọc đáp án thành tiếng; 即時応答 không in cả câu hỏi
  const spoken = !!listen && quiz.options.length === 3;
  const hideQuestion = spoken && !listen.image;
  return (
    <div className="space-y-3">
      <p className="font-medium">Câu {num}. {!hideQuestion && <Html inline html={quiz.q} />}</p>
      <div className={`grid gap-2 ${spoken ? 'grid-cols-3' : 'sm:grid-cols-2'}`}>
        {quiz.options.map((o, i) => (
          <button type="button" key={i} aria-pressed={picked === i} onClick={() => onPick(i)}
            className={`flex items-center gap-2 rounded-lg border px-3 py-2 text-left hover:border-accent ${picked === i ? 'border-accent bg-accent/10' : 'border-line'}`}>
            <span className="text-muted">{i + 1}</span>
            {!spoken && <span className="flex-1" dangerouslySetInnerHTML={{ __html: o.html }} />}
          </button>
        ))}
      </div>
    </div>
  );
}

export default function ExamView({ blocks, scoreKey, onComplete }: { blocks: Block[]; scoreKey: string; onComplete?: () => void }) {
  const { intro, sections } = split(blocks);
  const [attempt, setAttempt] = useState<Attempt | null>(null);
  const [now, setNow] = useState(0);
  const [review, setReview] = useState(false);
  const top = useRef<HTMLDivElement>(null);
  const scores = useProgress().scores;
  const level = scoreKey.split(':')[0];
  const { pass, scores: parts } = EXAM[level];
  /** Các câu thuộc một phần tính điểm: câu có ghi riêng (đọc hiểu) thì theo câu, còn lại theo phần thi */
  const scored = (key: ScoreKey) => sections.flatMap((s) => s.items.filter((x) => x.b.t === 'quiz' && (x.b.score ?? s.score) === key));

  useEffect(() => { setNow(Date.now()); setAttempt(loadAttempt(scoreKey)); }, [scoreKey]);
  const running = attempt?.phase === 'run';
  useEffect(() => {
    if (!running) return;
    const id = setInterval(() => setNow(Date.now()), 500);
    return () => clearInterval(id);
  }, [running]);

  // Cập nhật theo trạng thái mới nhất để các lần bấm liên tiếp không ghi đè nhau
  const update = (change: (a: Attempt) => Attempt) => setAttempt((a) => a && change(a));
  useEffect(() => {
    if (!attempt) return;
    try {
      localStorage.setItem(storeKey(scoreKey), JSON.stringify(attempt));
    } catch { /* không lưu được bài đang làm thì vẫn thi tiếp trong phiên này */ }
  }, [attempt, scoreKey]);

  const quizzes = sections.flatMap((s) => s.items.filter((x) => x.b.t === 'quiz'));
  const tally = (answers: Attempt['answers'], list: Section['items']) => {
    const qs = list.filter((x) => x.b.t === 'quiz');
    return { total: qs.length, correct: qs.filter((x) => (x.b as QuizBlock).options[answers[x.i]]?.correct).length };
  };

  const submit = () => {
    if (!attempt) return;
    top.current?.scrollIntoView();
    if (attempt.stage + 1 < sections.length) {
      update((a) => ({ ...a, stage: a.stage + 1, phase: 'ready' }));
      return;
    }
    update((a) => ({ ...a, phase: 'done' }));
    for (const { key } of parts) {
      const t = tally(attempt.answers, scored(key));
      setScore(`${scoreKey}:${key}`, t.correct, t.total);
    }
    const all = tally(attempt.answers, quizzes);
    setScore(scoreKey, all.correct, all.total);
    for (const { b, i } of quizzes) {
      const q = b as QuizBlock;
      if (!q.context && attempt.answers[i] !== undefined && !q.options[attempt.answers[i]].correct) addMissed(`${level}:q:${q.id}`);
    }
    onComplete?.();
  };

  const left = attempt && running ? Math.max(0, Math.ceil((attempt.deadline - now) / 1000)) : 0;
  const expired = running && now > 0 && left === 0;
  useEffect(() => { if (expired) submit(); }, [expired]); // eslint-disable-line react-hooks/exhaustive-deps

  if (!attempt) return <p className="text-muted">Đang tải đề…</p>;

  const reset = () => { setReview(false); update(() => NEW); top.current?.scrollIntoView(); };
  let num = 0;
  const numbers = new Map(quizzes.map((x) => [x.i, ++num]));

  if (attempt.phase === 'done') {
    const rows = parts.map((p) => {
      const t = tally(attempt.answers, scored(p.key));
      return { ...p, ...t, point: t.total ? Math.round((t.correct / t.total) * p.max) : 0 };
    });
    const total = rows.reduce((a, r) => a + r.point, 0);
    const passed = total >= pass && rows.every((r) => r.point >= r.min);
    // Số câu đúng theo từng mondai, để biết cần ôn phần nào
    const mondai: { name: string; items: Section['items'] }[] = [];
    for (const s of sections) {
      for (const x of s.items) {
        const head = x.b.t === 'html' ? /<h3>(.*?)<\/h3>/.exec(x.b.html)?.[1] : undefined;
        if (head) mondai.push({ name: `${s.title.split(' (')[0]} · ${head}`, items: [] });
        else if (x.b.t === 'quiz') mondai[mondai.length - 1]?.items.push(x);
      }
    }
    return (
      <div ref={top} className="space-y-5">
        <div className="card space-y-3" aria-live="polite">
          <h3 className={`text-xl font-bold ${passed ? 'text-good' : 'text-bad'}`}>{passed ? 'Đạt' : 'Chưa đạt'}: {total}/180 điểm (đỗ từ {pass})</h3>
          <ul className="space-y-1">
            {rows.map((r) => (
              <li key={r.label}>{r.label}: <strong className={r.point < r.min ? 'text-bad' : ''}>{r.point}/{r.max}</strong> (liệt dưới {r.min}) · đúng {r.correct}/{r.total} câu</li>
            ))}
          </ul>
          <p className="text-sm text-muted">Điểm quy đổi theo tỉ lệ câu đúng, chỉ để ước lượng. JLPT thật chấm theo thang hiệu chỉnh.</p>
          <ul className="space-y-1 border-t border-line pt-3 text-sm">
            {mondai.map((m) => {
              const t = tally(attempt.answers, m.items);
              return <li key={m.name} className="flex justify-between gap-3"><span>{m.name}</span><span className={t.correct * 2 < t.total ? 'text-bad' : 'text-muted'}>{t.correct}/{t.total}</span></li>;
            })}
          </ul>
          <div className="flex flex-wrap gap-2">
            <button type="button" className="btn-primary" aria-expanded={review} onClick={() => setReview(!review)}>{review ? 'Ẩn bài làm' : 'Xem lại bài làm và giải thích'}</button>
            <button type="button" className="btn" onClick={reset}>Làm lại từ đầu</button>
          </div>
        </div>
        {review && sections.map((s) => (
          <section key={s.title} className="space-y-5">
            <h3 className="text-lg font-bold">{s.title}</h3>
            {s.items.map(({ b, i }) => {
              if (b.t === 'html') return <Html key={i} html={b.html} />;
              if (b.t === 'listen') return <ListenCard key={i} block={b} />;
              if (b.t !== 'quiz') return null;
              return <Quiz key={i} quiz={b} num={numbers.get(i)!} picked={attempt.answers[i] ?? -1} onPick={() => {}} />;
            })}
          </section>
        ))}
      </div>
    );
  }

  const section = sections[attempt.stage];
  if (attempt.phase === 'ready') {
    const last = parts.every((p) => scores[`${scoreKey}:${p.key}`]);
    return (
      <div ref={top} className="space-y-4">
        {attempt.stage === 0 && intro.map((b, i) => (b.t === 'html' ? <Html key={i} html={b.html} /> : null))}
        {attempt.stage === 0 && last && <p className="text-sm text-muted">Lần thi trước: đúng {scores[scoreKey]?.correct}/{scores[scoreKey]?.total} câu.</p>}
        <ol className="card space-y-1">
          {sections.map((s, i) => (
            <li key={s.title} className={i === attempt.stage ? 'font-semibold' : 'text-muted'}>
              {i + 1}. {s.title}: {s.minutes} phút, {s.items.filter((x) => x.b.t === 'quiz').length} câu{i < attempt.stage ? ' (đã nộp)' : ''}
            </li>
          ))}
        </ol>
        <p className="text-sm text-muted">Đồng hồ chạy ngay khi bắt đầu, hết giờ tự nộp. Đã nộp thì không quay lại phần đó. Đáp án và giải thích hiện sau khi nộp cả 3 phần. Phần nghe mỗi câu chỉ phát một lần.</p>
        <div className="flex flex-wrap gap-2">
          <button type="button" className="btn-primary" onClick={() => {
            setNow(Date.now());
            update((a) => ({ ...a, phase: 'run', deadline: Date.now() + section.minutes * 60_000 }));
          }}>Bắt đầu phần {attempt.stage + 1}</button>
          {attempt.stage > 0 && <button type="button" className="btn" onClick={() => confirm('Bỏ bài đang làm và thi lại từ đầu?') && reset()}>Huỷ bài thi</button>}
        </div>
      </div>
    );
  }

  const qs = section.items.filter((x) => x.b.t === 'quiz');
  const missing = qs.filter((x) => attempt.answers[x.i] === undefined).length;
  return (
    <div ref={top} className="space-y-5">
      <div className="card sticky top-14 z-20 flex flex-wrap items-center justify-between gap-2 !py-2">
        <span className="font-semibold">{section.title}</span>
        <span className={`flex items-center gap-2 tabular-nums ${left <= 300 ? 'text-bad' : ''}`} role="timer">
          <Clock size={16} /> {Math.floor(left / 60)}:{String(left % 60).padStart(2, '0')} · còn {missing} câu
        </span>
      </div>
      {section.items.map(({ b, i }, k) => {
        if (b.t === 'html') return <Html key={i} html={b.html} />;
        if (b.t === 'listen') {
          return (
            <div key={i} className="card space-y-3">
              <h4 className="font-semibold">{b.title}</h4>
              {/* eslint-disable-next-line @next/next/no-img-element */}
              {b.image && <img src={b.image.src} alt="Tranh minh hoạ tình huống" className="mx-auto max-h-80 rounded-lg" />}
              <OnceAudio src={b.audio} done={attempt.played.includes(i)} onDone={() => update((a) => ({ ...a, played: [...a.played, i] }))} />
            </div>
          );
        }
        if (b.t !== 'quiz') return null;
        const prev = section.items[k - 1]?.b;
        return (
          <div key={i} className="card">
            <ExamQuestion quiz={b} num={numbers.get(i)!} listen={prev?.t === 'listen' ? prev : null} picked={attempt.answers[i]}
              onPick={(c) => update((a) => ({ ...a, answers: { ...a.answers, [i]: c } }))} />
          </div>
        );
      })}
      <button type="button" className="btn-primary" onClick={() => (!missing || confirm(`Còn ${missing} câu chưa làm. Vẫn nộp phần này?`)) && submit()}>
        Nộp phần {attempt.stage + 1}
      </button>
    </div>
  );
}
