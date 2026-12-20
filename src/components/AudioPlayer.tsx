'use client';
import { Pause, Play, Repeat } from 'lucide-react';
import { useEffect, useRef, useState } from 'react';

const SPEEDS = [0.75, 1, 1.25];
const time = (s: number) => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, '0')}`;

export default function AudioPlayer({ src }: { src: string }) {
  const ref = useRef<HTMLAudioElement>(null);
  const [playing, setPlaying] = useState(false);
  const [now, setNow] = useState(0);
  const [length, setLength] = useState(0);
  const [speed, setSpeed] = useState(1);
  const [loop, setLoop] = useState(false);
  const [a, setA] = useState<number | null>(null);
  const [b, setB] = useState<number | null>(null);
  const [error, setError] = useState(false);

  useEffect(() => {
    // Lỗi hoặc metadata có thể đã xong trước khi React gắn sự kiện
    const el = ref.current!;
    if (el.error) setError(true);
    else if (el.readyState > 0) setLength(el.duration);
  }, []);
  useEffect(() => { if (ref.current) ref.current.playbackRate = speed; }, [speed]);

  const tick = () => {
    const el = ref.current!;
    if (a !== null && b !== null && el.currentTime >= b) el.currentTime = a;
    setNow(el.currentTime);
  };
  const toggle = () => {
    const el = ref.current!;
    if (!el.paused) { el.pause(); return; }
    document.querySelectorAll('audio').forEach((x) => x !== el && x.pause());
    el.playbackRate = speed;
    el.play().catch(() => setError(true));
  };
  const markAB = () => {
    if (a === null) setA(now);
    else if (b === null && now > a + 0.5) { setB(now); ref.current!.currentTime = a; }
    else { setA(null); setB(null); }
  };

  return (
    <div className="rounded-xl border border-line bg-bg p-3">
      <audio ref={ref} src={src} preload="metadata" loop={loop}
        onPlay={() => setPlaying(true)} onPause={() => setPlaying(false)} onTimeUpdate={tick}
        onLoadedMetadata={(e) => setLength(e.currentTarget.duration)}
        onEnded={(e) => { if (a !== null && b !== null) { e.currentTarget.currentTime = a; void e.currentTarget.play(); } }}
        onError={() => setError(true)} />
      {error ? (
        <p className="text-sm text-bad">Không phát được file âm thanh. Hãy chạy <code>npm run data</code> để chép lại file, rồi tải lại trang.</p>
      ) : (
        <>
          <div className="flex items-center gap-3">
            <button type="button" className="btn-primary !rounded-full !p-3" aria-label={playing ? 'Tạm dừng' : 'Phát'} onClick={toggle}>
              {playing ? <Pause size={18} /> : <Play size={18} />}
            </button>
            <input type="range" className="min-w-0 flex-1" aria-label="Tua" min={0} max={length || 1} step={0.1} value={Math.min(now, length || 1)}
              onChange={(e) => { const v = Number(e.target.value); ref.current!.currentTime = v; setNow(v); }} />
            <span className="text-xs tabular-nums text-muted">{time(now)} / {time(length)}</span>
          </div>
          <div className="mt-2 flex flex-wrap items-center gap-2 text-sm">
            {SPEEDS.map((s) => (
              <button type="button" key={s} className="chip" aria-pressed={speed === s} onClick={() => setSpeed(s)}>{s}x</button>
            ))}
            <button type="button" className="chip" aria-pressed={loop} onClick={() => setLoop(!loop)}><Repeat size={14} /> Lặp cả bài</button>
            <button type="button" className="chip" aria-pressed={a !== null} onClick={markAB}>
              {a === null ? 'Đặt điểm A' : b === null ? `A ${time(a)} → đặt B` : `Lặp ${time(a)}–${time(b)} (bỏ)`}
            </button>
          </div>
        </>
      )}
    </div>
  );
}
