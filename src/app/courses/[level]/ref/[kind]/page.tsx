import Link from 'next/link';
import { notFound } from 'next/navigation';
import RefBrowser from '@/components/RefBrowser';
import { LEVELS } from '@/lib/data';
import { getRef, isLevel, REF_KINDS, type RefKind } from '@/lib/ref';

export const dynamicParams = false;
export const generateStaticParams = () => LEVELS.flatMap((level) => Object.keys(REF_KINDS).map((kind) => ({ level, kind })));

export default async function Ref({ params }: { params: Promise<{ level: string; kind: string }> }) {
  const { level, kind } = await params;
  if (!isLevel(level) || !(kind in REF_KINDS)) notFound();
  const items = getRef(level, kind as RefKind);
  const translated = items.filter((i) => i.vi).length;
  return (
    <div className="space-y-4">
      <h1 className="text-2xl font-bold">Tra cứu {level.toUpperCase()}</h1>
      <nav className="flex flex-wrap gap-2" aria-label="Loại dữ liệu">
        {Object.entries(REF_KINDS).map(([k, label]) => (
          <Link key={k} href={`/courses/${level}/ref/${k}`} className="chip" aria-current={k === kind ? 'page' : undefined}>
            {k === kind ? <b className="text-accent">{label}</b> : label}
          </Link>
        ))}
        {LEVELS.filter((l) => l !== level).map((l) => <Link key={l} href={`/courses/${l}/ref/${kind}`} className="chip text-muted">{l.toUpperCase()}</Link>)}
      </nav>
      <p className="text-sm text-muted">
        {translated.toLocaleString('vi-VN')}/{items.length.toLocaleString('vi-VN')} mục có nghĩa tiếng Việt (lấy từ khoá học), còn lại bằng tiếng Anh.
        Phân cấp N5–N1 là ước lượng của cộng đồng, không phải danh sách chính thức của JLPT.
      </p>
      <RefBrowser key={`${level}-${kind}`} items={items} writable={kind !== 'grammar'} />
      <p className="text-xs text-muted">
        Nguồn: <a className="underline" href="https://github.com/evanclan/OpenJLPT" target="_blank" rel="noreferrer">OpenJLPT</a> (CC BY-SA 4.0), dùng JMdict, KANJIDIC2 (EDRDG), danh sách của Jonathan Waller và Tatoeba.
      </p>
    </div>
  );
}
