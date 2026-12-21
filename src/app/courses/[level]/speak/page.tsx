import { notFound } from 'next/navigation';
import ShadowSession from '@/components/ShadowSession';
import { READY } from '@/lib/data';

export const dynamicParams = false;
export const generateStaticParams = () => READY.map((level) => ({ level }));

export default async function Speak({ params }: { params: Promise<{ level: string }> }) {
  const { level } = await params;
  if (!READY.includes(level)) notFound();
  return (
    <div className="space-y-5">
      <header>
        <h1 className="text-2xl font-bold">Luyện nói {level.toUpperCase()}: nhại theo</h1>
        <p className="text-sm text-muted">Nghe mẫu, ghi âm giọng bạn rồi nghe lại để so sánh nhịp điệu và ngữ điệu. Mỗi ngày nhại 10–15 câu sẽ giúp bạn nói trôi chảy hơn.</p>
      </header>
      <ShadowSession level={level} />
    </div>
  );
}
