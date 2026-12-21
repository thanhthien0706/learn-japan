'use client';
import { Volume2 } from 'lucide-react';
import { useEffect, useState } from 'react';
import { hasJapaneseVoice, speak } from '@/lib/speak';
import Html from './Html';
import RecorderBar from './RecorderBar';

const RATES = [[0.6, 'Chậm'], [0.85, 'Vừa'], [1, 'Thường']] as const;

/** Nhại theo một câu: nghe mẫu (giọng máy, chọn tốc độ), ghi âm, nghe lại và so sánh */
export default function ShadowPanel({ text, html, vi, onRecorded }: { text: string; html?: string; vi?: string; onRecorded?: () => void }) {
  const [rate, setRate] = useState<number>(0.85);
  const [showVi, setShowVi] = useState(false);
  const [noVoice, setNoVoice] = useState(false);

  useEffect(() => {
    if (!('speechSynthesis' in window)) { setNoVoice(true); return; }
    const check = () => setNoVoice(!hasJapaneseVoice());
    check();
    speechSynthesis.addEventListener('voiceschanged', check);
    return () => speechSynthesis.removeEventListener('voiceschanged', check);
  }, []);

  return (
    <div className="space-y-3">
      <p lang="ja" className="text-xl leading-loose">{html ? <Html inline html={html} /> : text}</p>
      {vi && (showVi
        ? <p className="text-sm text-muted">{vi}</p>
        : <button type="button" className="text-sm text-muted underline" onClick={() => setShowVi(true)}>Xem nghĩa</button>)}
      <div className="flex flex-wrap items-center gap-2">
        <button type="button" className="btn-primary" onClick={() => speak(text, { rate })}><Volume2 size={16} /> Nghe mẫu</button>
        {RATES.map(([r, name]) => (
          <button type="button" key={r} className="chip" aria-pressed={rate === r} onClick={() => setRate(r)}>{name}</button>
        ))}
      </div>
      {noVoice && <p className="text-xs text-bad">Máy này chưa có giọng đọc tiếng Nhật nên tiếng mẫu có thể sai. Hãy cài giọng Nhật trong phần cài đặt giọng nói của hệ điều hành.</p>}
      <RecorderBar onDone={onRecorded} onCompare={(playMine) => speak(text, { rate, onEnd: playMine })} />
    </div>
  );
}
