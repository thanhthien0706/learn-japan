'use client';
import { Mic } from 'lucide-react';
import { useState } from 'react';
import type { ListenBlock } from '@/lib/types';
import AudioPlayer from './AudioPlayer';
import Html from './Html';
import RecorderBar from './RecorderBar';

export default function ListenCard({ block }: { block: ListenBlock }) {
  const [show, setShow] = useState(false);
  const [shadow, setShadow] = useState(false);
  return (
    <div className="card space-y-3">
      <h3 className="font-semibold">{block.title}</h3>
      {/* eslint-disable-next-line @next/next/no-img-element */}
      {block.image && <img src={block.image.src} alt={block.image.alt} loading="lazy" className="mx-auto max-h-80 rounded-lg" />}
      {block.situation && <Html html={block.situation} className="text-sm text-muted" />}
      <AudioPlayer src={block.audio} />
      <div className="flex flex-wrap gap-2">
        <button type="button" className="btn" aria-expanded={show} onClick={() => setShow(!show)}>{show ? 'Ẩn script' : 'Hiện script và bản dịch'}</button>
        <button type="button" className="btn" aria-expanded={shadow} onClick={() => setShadow(!shadow)}><Mic size={16} /> Nhại theo</button>
      </div>
      {shadow && (
        <div className="space-y-2 rounded-lg bg-bg p-3">
          <p className="text-sm text-muted">Nghe lại bản gốc ở trên, rồi ghi âm giọng bạn nói theo và nghe lại để so sánh.</p>
          <RecorderBar />
        </div>
      )}
      {show && (
        <div className="space-y-3 rounded-lg bg-bg p-3">
          <ul lang="ja" className="space-y-1">{block.lines.map((l, i) => <li key={i}><Html inline html={l} /></li>)}</ul>
          <ul className="space-y-1 border-t border-line pt-3 text-sm text-muted">{block.vi.map((l, i) => <li key={i}><Html inline html={l} /></li>)}</ul>
        </div>
      )}
    </div>
  );
}
