'use client';
import { BookOpen, Moon, Sun, Type } from 'lucide-react';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { useProgress } from '@/lib/progress';

/** Trạng thái nằm ở class trên <html>, được đặt trước khi vẽ bởi script trong layout */
function toggle(cls: 'dark' | 'no-furigana') {
  const on = document.documentElement.classList.toggle(cls);
  try { localStorage.setItem(cls, on ? '1' : '0'); } catch { /* chế độ riêng tư */ }
}

export default function Header() {
  const pathname = usePathname();
  const last = useProgress().last;
  // Đang ở trang của cấp nào thì mở thư viện của cấp đó; ở nơi khác thì theo cấp học gần nhất
  const level = /^\/courses\/(n[1-5])(\/|$)/.exec(pathname)?.[1] ?? last?.level ?? 'n5';
  return (
    <header className="sticky top-0 z-10 border-b border-line bg-bg/95 backdrop-blur">
      <div className="mx-auto flex max-w-5xl items-center gap-1 px-4 py-2">
        <Link href="/" className="mr-auto font-bold"><span lang="ja" className="mr-2 text-accent">日本語</span>Học tiếng Nhật</Link>
        <Link href={`/courses/${level}/library`} className="icon-btn" aria-label="Thư viện tài liệu" title="Thư viện tài liệu"><BookOpen size={20} /></Link>
        <button type="button" className="icon-btn" aria-label="Ẩn/hiện furigana" title="Ẩn/hiện furigana" onClick={() => toggle('no-furigana')}><Type size={20} /></button>
        <button type="button" className="icon-btn" aria-label="Đổi giao diện sáng/tối" title="Sáng/Tối" onClick={() => toggle('dark')}>
          <Moon size={20} className="dark:hidden" /><Sun size={20} className="hidden dark:block" />
        </button>
      </div>
    </header>
  );
}
