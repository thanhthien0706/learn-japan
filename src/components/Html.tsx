'use client';
import { memo, type MouseEvent } from 'react';
import { playClip, speak } from '@/lib/speak';

function onClick(e: MouseEvent) {
  const btn = (e.target as HTMLElement).closest<HTMLElement>('button[data-say]');
  if (!btn) return;
  const { say = '', audio, start, dur } = btn.dataset;
  if (audio) playClip(audio, Number(start), Number(dur), say);
  else speak(say);
}

/** HTML trong src/data đã được lọc sạch khi tạo dữ liệu; sửa tay thì không thêm script */
function Html({ html, className = '', inline = false }: { html: string; className?: string; inline?: boolean }) {
  const Tag = inline ? 'span' : 'div';
  return <Tag className={`${inline ? '' : 'prose-jp '}${className}`} onClick={onClick} dangerouslySetInnerHTML={{ __html: html }} />;
}
export default memo(Html);
