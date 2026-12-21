'use client';
import { Mic, Square } from 'lucide-react';
import { useRef } from 'react';
import { useRecorder } from '@/lib/recorder';

const time = (s: number) => `0:${String(s).padStart(2, '0')}`;

/** Ghi âm giọng người học rồi nghe lại. onCompare nhận một hàm phát bản ghi để nối sau tiếng mẫu. */
export default function RecorderBar({ onCompare, onDone }: { onCompare?: (playMine: () => void) => void; onDone?: () => void }) {
  const rec = useRecorder(onDone);
  const mine = useRef<HTMLAudioElement>(null);
  return (
    <div className="space-y-2">
      <div className="flex flex-wrap items-center gap-2">
        {rec.state === 'recording' ? (
          <button type="button" className="btn-primary" onClick={rec.stop}><Square size={16} /> Dừng ({time(rec.seconds)})</button>
        ) : (
          <button type="button" className="btn" onClick={() => void rec.start()}><Mic size={16} /> {rec.state === 'ready' ? 'Ghi lại' : 'Ghi âm'}</button>
        )}
        {rec.state === 'recording' && (
          <span role="status" className="inline-flex items-center gap-2 text-sm text-bad">
            <span className="h-2.5 w-2.5 animate-pulse rounded-full bg-bad" aria-hidden /> Đang ghi, hãy nói theo mẫu
          </span>
        )}
        {rec.state === 'ready' && onCompare && (
          <button type="button" className="btn" onClick={() => onCompare(() => { void mine.current?.play(); })}>So sánh: mẫu rồi đến bạn</button>
        )}
      </div>
      {rec.state === 'ready' && rec.url && <audio ref={mine} controls src={rec.url} className="w-full" aria-label="Bản ghi của bạn" />}
      {rec.state === 'error' && <p role="alert" className="text-sm text-bad">{rec.error}</p>}
      {rec.state === 'idle' && <p className="text-xs text-muted">Nên đeo tai nghe để micro không thu lại tiếng mẫu. Bản ghi chỉ nằm trong trình duyệt, không gửi đi đâu.</p>}
    </div>
  );
}
