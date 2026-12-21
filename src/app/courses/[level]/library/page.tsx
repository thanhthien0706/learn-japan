import { Download } from 'lucide-react';
import Link from 'next/link';
import RefLinks from '@/components/RefLinks';
import { getIndex, LEVELS } from '@/lib/data';
import { CATEGORY_LABEL, type Category } from '@/lib/types';

export const dynamicParams = false;
export const generateStaticParams = () => LEVELS.map((level) => ({ level }));

const PDFS: Record<string, string[][]> = {
  n5: [
    ['checklist-14-ngay-nhap-mon-tieng-nhat.pdf', 'Checklist 14 ngày nhập môn'],
    ['tap-viet-hiragana-katakana-nihongofree-1.pdf', 'Sổ tập viết Hiragana và Katakana'],
    ['so-tay-ngu-phap-minna-n5-bai-1-25-nihongofree.pdf', 'Sổ tay ngữ pháp Minna bài 1–25'],
    ['tong-hop-ngu-phap-n5-nihongofree.pdf', 'Tổng hợp ngữ pháp N5'],
  ],
  n4: [
    ['checklist-14-ngay-nhap-mon-tieng-nhat.pdf', 'Checklist 14 ngày nhập môn'],
    ['tong-hop-ngu-phap-n4-nihongofree.pdf', 'Tổng hợp ngữ pháp N4'],
  ],
  n3: [
    ['checklist-14-ngay-nhap-mon-tieng-nhat.pdf', 'Checklist 14 ngày nhập môn'],
    ['tong-hop-ngu-phap-n3-nihongofree.pdf', 'Tổng hợp ngữ pháp N3'],
  ],
};

export default async function Library({ params }: { params: Promise<{ level: string }> }) {
  const { level } = await params;
  const index = getIndex(level);
  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold">Thư viện {level.toUpperCase()}</h1>
      <RefLinks level={level} />
      {index.length > 0 && (
        <>
          <p className="text-sm text-muted">Toàn bộ {index.length} bài, tra cứu tự do ngoài lộ trình. Nguồn: tài liệu NihongoFree, dùng cho việc học cá nhân.</p>
          <section className="card">
            <h2 className="mb-2 font-semibold">File PDF</h2>
            <ul className="space-y-1 text-sm">
              {(PDFS[level] ?? []).map(([file, name]) => (
                <li key={file}><a className="inline-flex items-center gap-2 hover:text-accent" href={`/${level}/pdf/${file}`} target="_blank"><Download size={14} /> {name}</a></li>
              ))}
            </ul>
          </section>
          {(Object.keys(CATEGORY_LABEL) as Category[]).map((c) => (
            <details key={c} className="card">
              <summary className="cursor-pointer font-semibold">{CATEGORY_LABEL[c]} ({index.filter((l) => l.category === c).length})</summary>
              <ul className="mt-2 space-y-1 text-sm">
                {index.filter((l) => l.category === c)
                  .sort((a, b) => a.id.localeCompare(b.id, 'en', { numeric: true }))
                  .map((l) => <li key={l.id}><Link className="hover:text-accent" href={`/courses/${level}/library/${l.id}`}>{l.title}</Link></li>)}
              </ul>
            </details>
          ))}
        </>
      )}
    </div>
  );
}
