import type { Metadata } from 'next';
import { Klee_One, Noto_Sans, Noto_Sans_JP } from 'next/font/google';
import Header from '@/components/Header';
import './globals.css';

const sans = Noto_Sans({ subsets: ['latin', 'vietnamese'], variable: '--font-sans' });
const jp = Noto_Sans_JP({ weight: ['400', '700'], preload: false, variable: '--font-jp' });
const klee = Klee_One({ weight: '400', preload: false, variable: '--font-klee' });

export const metadata: Metadata = { title: 'Học tiếng Nhật N5 → N1', description: 'Lộ trình tự học tiếng Nhật theo ngày' };

// Đặt sáng/tối và furigana trước khi vẽ để không bị nháy
const boot = `try{var c=document.documentElement.classList,d=localStorage.getItem('dark');
if(d==='1'||(d===null&&matchMedia('(prefers-color-scheme: dark)').matches))c.add('dark');
if(localStorage.getItem('no-furigana')==='1')c.add('no-furigana')}catch(e){}`;

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="vi" className={`${sans.variable} ${jp.variable} ${klee.variable}`} suppressHydrationWarning>
      <head><script dangerouslySetInnerHTML={{ __html: boot }} /></head>
      <body>
        <Header />
        <main className="mx-auto max-w-5xl px-4 py-8">{children}</main>
      </body>
    </html>
  );
}
