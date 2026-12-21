'use client';
import { ArrowRight, Download, Upload } from 'lucide-react';
import Link from 'next/link';
import { useRef, useState } from 'react';
import { exportProgress, importProgress, useProgress } from '@/lib/progress';
import ProgressTracker from './ProgressTracker';

export type LevelSummary = { level: string; days: { day: number; title: string; keys: string[] }[] };

export default function Dashboard({ levels }: { levels: LevelSummary[] }) {
  const progress = useProgress();
  const file = useRef<HTMLInputElement>(null);
  const [message, setMessage] = useState('');

  const started = levels.filter((l) => l.days.length);
  // Chưa có bài đang học thì vào cấp đầu tiên còn bài chưa xong (hết N5 sẽ sang N4)
  const lastLevel = started.find((l) => l.level === progress.last?.level)
    ?? started.find((l) => l.days.some((d) => d.keys.some((k) => !progress.done[k]))) ?? levels[0];
  // Ngày cũ chỉ còn thiếu luyện nói thì không kéo người học quay lại
  const unfinished = lastLevel.days.find((d) => d.keys.some((k) => !progress.done[k] && !k.includes(':speak:')));
  const lastDay = lastLevel.days.find((d) => d.day === progress.last?.day);
  const target = lastDay && lastDay.keys.some((k) => !progress.done[k]) ? lastDay : unfinished ?? lastLevel.days.at(-1)!;

  const download = () => {
    const url = URL.createObjectURL(new Blob([exportProgress()], { type: 'application/json' }));
    const a = document.createElement('a');
    a.href = url;
    a.download = `tien-trinh-tieng-nhat-${new Date().toISOString().slice(0, 10)}.json`;
    a.click();
    URL.revokeObjectURL(url);
  };
  const upload = async (f: File) => {
    try {
      const text = await f.text();
      if (!confirm('Nhập file này sẽ thay toàn bộ tiến trình hiện tại. Tiếp tục?')) return;
      importProgress(text);
      setMessage('Đã khôi phục tiến trình.');
    } catch {
      setMessage('Không đọc được file: đây không phải file tiến trình hợp lệ.');
    }
  };

  return (
    <div className="space-y-10">
      <section className="card !p-6">
        <p className="text-sm text-muted">{progress.last ? 'Bài đang học' : 'Bắt đầu từ con số 0'} · {lastLevel.level.toUpperCase()}</p>
        <h1 className="mt-1 text-2xl font-bold">Ngày {target.day}: {target.title}</h1>
        <Link href={`/courses/${lastLevel.level}/day/${target.day}`} className="btn-primary mt-4">
          {progress.last ? 'Tiếp tục học' : 'Bắt đầu học'} <ArrowRight size={18} />
        </Link>
      </section>

      <section className="space-y-3">
        <h2 className="text-lg font-semibold">Lộ trình N5 → N1</h2>
        {levels.map((l) => (
          <div key={l.level} className="card">
            {l.days.length ? (
              <Link href={`/courses/${l.level}`} className="block space-y-2">
                <p className="font-semibold">{l.level.toUpperCase()} <span className="font-normal text-muted">· {l.days.length} ngày</span></p>
                <ProgressTracker keys={[...new Set(l.days.flatMap((d) => d.keys))]} />
              </Link>
            ) : (
              <Link href={`/courses/${l.level}`} className="block text-muted"><b>{l.level.toUpperCase()}</b> · chưa có lộ trình, có danh sách tra cứu</Link>
            )}
          </div>
        ))}
      </section>

      <section className="space-y-2">
        <h2 className="text-lg font-semibold">Sao lưu tiến trình</h2>
        <p className="text-sm text-muted">Tiến trình chỉ lưu trong trình duyệt này. Hãy xuất file để giữ bản sao hoặc chuyển sang máy khác.</p>
        <div className="flex flex-wrap gap-2">
          <button type="button" className="btn" onClick={download}><Download size={16} /> Xuất file JSON</button>
          <button type="button" className="btn" onClick={() => file.current?.click()}><Upload size={16} /> Nhập file JSON</button>
          <input ref={file} type="file" accept="application/json,.json" className="hidden"
            onChange={(e) => { const f = e.target.files?.[0]; if (f) void upload(f); e.target.value = ''; }} />
        </div>
        <p role="status" className="text-sm">{message}</p>
      </section>
    </div>
  );
}
