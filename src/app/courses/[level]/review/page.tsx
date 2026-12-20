import ReviewSession from '@/components/ReviewSession';
import { READY } from '@/lib/data';

export const dynamicParams = false;
export const generateStaticParams = () => READY.map((level) => ({ level }));

export default async function Review({ params }: { params: Promise<{ level: string }> }) {
  const { level } = await params;
  return (
    <div className="space-y-5">
      <header>
        <h1 className="text-2xl font-bold">Ôn tập ngắt quãng</h1>
        <p className="text-sm text-muted">Tự nhớ trước rồi mới lật. Nhớ được thì thẻ quay lại sau 1, 3, 7, 14, 30, 60 ngày.</p>
      </header>
      <ReviewSession level={level} />
    </div>
  );
}
