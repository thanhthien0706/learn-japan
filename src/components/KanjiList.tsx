'use client';
import { useEffect, useRef, useState } from 'react';
import type { Kanji } from '@/lib/types';
import Html from './Html';
import Say from './Say';
import WritingCanvas from './WritingCanvas';

export default function KanjiList({ items }: { items: Kanji[] }) {
  const [i, setI] = useState(0);
  const k = items[i];
  const root = useRef<HTMLDivElement>(null);
  useEffect(() => {
    // Bảng tổng quan phía trên bài liên kết tới "#k-<chữ>": chọn chữ đó và cuộn tới
    const onClick = (e: MouseEvent) => {
      const href = (e.target as HTMLElement).closest('a')?.getAttribute('href');
      if (!href?.startsWith('#k-')) return;
      const n = items.findIndex((x) => x.char === decodeURIComponent(href.slice(3)));
      if (n < 0) return;
      e.preventDefault();
      setI(n);
      root.current?.scrollIntoView({ behavior: 'smooth' });
    };
    document.addEventListener('click', onClick);
    return () => document.removeEventListener('click', onClick);
  }, [items]);
  return (
    <div ref={root} className="scroll-mt-20 space-y-3">
      <div className="flex flex-wrap gap-2">
        {items.map((x, n) => (
          <button type="button" key={x.char} lang="ja" aria-pressed={n === i} onClick={() => setI(n)} className="chip !text-2xl">{x.char}</button>
        ))}
      </div>
      <div className="grid gap-3 lg:grid-cols-2">
        <div className="card space-y-2">
          <div className="flex items-center gap-3">
            <span lang="ja" className="kaisho text-6xl">{k.char}</span>
            <div>
              <p className="font-semibold text-accent">{k.hanviet}</p>
              <p>{k.meaning}</p>
              <p className="text-xs text-muted">{k.strokes}</p>
            </div>
          </div>
          <dl className="grid grid-cols-[3rem_1fr] gap-y-1 text-sm">
            <dt className="text-muted">On</dt><dd lang="ja">{k.on.join('、') || 'không dùng'}</dd>
            <dt className="text-muted">Kun</dt><dd lang="ja">{k.kun.join('、') || 'không dùng'}</dd>
          </dl>
          <ul className="space-y-1 border-t border-line pt-2">
            {k.words.map((w) => (
              <li key={w.jp} className="flex items-center gap-2">
                <span lang="ja" className="text-lg"><Html inline html={w.jp} /></span>
                <span className="flex-1 text-sm text-muted">{w.meaning}</span>
                <Say text={w.jp.replace(/<ruby>.*?<rt>(.*?)<\/rt><\/ruby>/g, '$1').replace(/<[^>]+>/g, '')} />
              </li>
            ))}
          </ul>
          {Object.entries(k.notes).map(([name, text]) => <p key={name} className="text-sm"><b>{name}:</b> {text}</p>)}
        </div>
        <div className="card"><WritingCanvas key={k.char} text={k.char} /></div>
      </div>
    </div>
  );
}
