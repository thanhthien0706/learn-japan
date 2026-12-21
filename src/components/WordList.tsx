'use client';
import { Mic, PenLine } from 'lucide-react';
import { useState } from 'react';
import { plainJa } from '@/lib/text';
import type { Word } from '@/lib/types';
import Html from './Html';
import Say from './Say';
import ShadowPanel from './ShadowPanel';
import WritingCanvas from './WritingCanvas';

export default function WordList({ items }: { items: Word[] }) {
  const [hide, setHide] = useState(false);
  const [shown, setShown] = useState<Set<number>>(new Set());
  const [writing, setWriting] = useState<number | null>(null);
  const [shadow, setShadow] = useState<number | null>(null);
  return (
    <div className="space-y-3">
      <button type="button" className="chip" aria-pressed={hide} onClick={() => { setHide(!hide); setShown(new Set()); }}>Ẩn nghĩa để tự kiểm tra</button>
      <ul className="grid gap-3 md:grid-cols-2">
        {items.map((w, i) => {
          const hidden = hide && !shown.has(i);
          return (
            <li key={i} className="card space-y-2">
              <div className="flex items-start gap-2">
                <div className="flex-1">
                  <p lang="ja" className="text-2xl"><Html inline html={w.jp} /></p>
                  <p className="text-sm">
                    {w.hanviet && <span className="mr-2 text-xs font-semibold text-accent">{w.hanviet}</span>}
                    {hidden
                      ? <button type="button" className="text-muted underline" onClick={() => setShown(new Set(shown).add(i))}>Xem nghĩa</button>
                      : <span>{w.meaning}</span>}
                  </p>
                  {w.tags.length > 0 && <p className="text-xs text-muted">{w.tags.join(' · ')}</p>}
                </div>
                <Say text={w.reading || w.word} />
                <button type="button" className="icon-btn" aria-label={`Tập viết ${w.word}`} aria-expanded={writing === i} onClick={() => setWriting(writing === i ? null : i)}>
                  <PenLine size={18} />
                </button>
              </div>
              {w.example && (
                <div className="border-t border-line pt-2 text-sm">
                  <div className="flex items-start gap-2">
                    <p lang="ja" className="flex-1"><Html inline html={w.example} /></p>
                    <button type="button" className="icon-btn" aria-label={`Nhại theo câu ví dụ của ${w.word}`} aria-expanded={shadow === i} onClick={() => setShadow(shadow === i ? null : i)}>
                      <Mic size={18} />
                    </button>
                  </div>
                  {!hidden && <p className="text-muted">{w.exampleVi}</p>}
                  {shadow === i && <div className="mt-2 rounded-lg bg-bg p-3"><ShadowPanel text={plainJa(w.example)} /></div>}
                </div>
              )}
              {w.note && !hidden && <p className="text-xs text-muted"><Html inline html={w.note} /></p>}
              {writing === i && <WritingCanvas text={w.word.replace(/[～〜\s]|（.*?）|\(.*?\)/g, '') || w.word} />}
            </li>
          );
        })}
      </ul>
    </div>
  );
}
