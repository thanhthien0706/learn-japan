'use client';
import { Volume2 } from 'lucide-react';
import { speak } from '@/lib/speak';

export default function Say({ text, label = 'Nghe phát âm' }: { text: string; label?: string }) {
  return (
    <button type="button" className="icon-btn" aria-label={label} title={label} onClick={() => speak(text)}>
      <Volume2 size={18} />
    </button>
  );
}
