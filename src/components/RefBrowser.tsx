'use client';
import { ChevronLeft, ChevronRight, PenLine } from 'lucide-react';
import { useState } from 'react';
import type { RefItem } from '@/lib/ref';
import Say from './Say';
import WritingCanvas from './WritingCanvas';

const PAGE = 40;

/** So khớp không phân biệt hoa thường và dấu tiếng Việt; NFC trả lại dakuten sau khi bỏ dấu */
const fold = (s: string) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd').normalize('NFC');

/** "{駅前|えきまえ}の" → ruby */
function Furigana({ text }: { text: string }) {
  return text.split(/(\{[^|{}]+\|[^|{}]+\})/).map((part, i) => {
    const m = /^\{(.+)\|(.+)\}$/.exec(part);
    return m ? <ruby key={i}>{m[1]}<rt>{m[2]}</rt></ruby> : part;
  });
}

export default function RefBrowser({ items, writable }: { items: RefItem[]; writable: boolean }) {
  const [query, setQuery] = useState('');
  const [page, setPage] = useState(0);
  const [writing, setWriting] = useState<string | null>(null);
  const q = fold(query.trim());
  const found = q ? items.filter((i) => fold(`${i.head} ${i.reading} ${i.hanviet} ${i.meaning}`).includes(q)) : items;
  const pages = Math.max(1, Math.ceil(found.length / PAGE));
  const go = (n: number) => { setPage(n); setWriting(null); window.scrollTo({ top: 0 }); };

  const pager = pages > 1 && (
    <div className="flex items-center justify-center gap-3 text-sm">
      <button type="button" className="icon-btn" aria-label="Trang trước" disabled={page === 0} onClick={() => go(page - 1)}><ChevronLeft size={20} /></button>
      <span className="text-muted">Trang {page + 1}/{pages}</span>
      <button type="button" className="icon-btn" aria-label="Trang sau" disabled={page >= pages - 1} onClick={() => go(page + 1)}><ChevronRight size={20} /></button>
    </div>
  );

  return (
    <div className="space-y-3">
      <input type="search" value={query} onChange={(e) => { setQuery(e.target.value); setPage(0); }} aria-label="Tìm kiếm"
        placeholder="Tìm chữ Nhật, cách đọc kana, Hán Việt hoặc nghĩa" className="w-full rounded-lg border border-line bg-surface px-3 py-2" />
      <p role="status" className="text-sm text-muted">{found.length.toLocaleString('vi-VN')} mục</p>
      <ul className="grid gap-3 md:grid-cols-2">
        {found.slice(page * PAGE, (page + 1) * PAGE).map((i) => (
          <li key={i.id} className="card space-y-2">
            <div className="flex items-start gap-2">
              <div className="flex-1">
                <p lang="ja" className="text-2xl">{i.head}{i.reading && <span className="ml-2 text-sm text-muted">{i.reading}</span>}</p>
                <p className="text-sm">
                  {i.hanviet && <span className="mr-2 text-xs font-semibold text-accent">{i.hanviet}</span>}
                  <span lang={i.vi ? 'vi' : 'en'}>{i.meaning}</span>
                </p>
              </div>
              <Say text={(i.reading || i.head).replace(/[～〜]/g, '')} />
              {writable && (
                <button type="button" className="icon-btn" aria-label={`Tập viết ${i.head}`} aria-expanded={writing === i.id} onClick={() => setWriting(writing === i.id ? null : i.id)}>
                  <PenLine size={18} />
                </button>
              )}
            </div>
            {i.details.map((d) => <p key={d} className="text-sm text-muted">{d}</p>)}
            {i.examples.map((e) => (
              <div key={e.ja} className="border-t border-line pt-2 text-sm">
                <div className="flex items-start gap-2">
                  <p lang="ja" className="flex-1"><Furigana text={e.furigana ?? e.ja} /></p>
                  <Say text={e.ja} label="Nghe câu ví dụ" />
                </div>
                <p lang={e.vi ? 'vi' : 'en'} className="text-muted">{e.tr}</p>
              </div>
            ))}
            {writing === i.id && <WritingCanvas text={i.head.replace(/[～〜\s]|（.*?）|\(.*?\)/g, '') || i.head} />}
          </li>
        ))}
      </ul>
      {pager}
    </div>
  );
}
