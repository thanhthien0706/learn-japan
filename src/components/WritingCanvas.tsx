'use client';
import { Eraser, Eye, EyeOff, Undo2 } from 'lucide-react';
import { useCallback, useEffect, useRef, useState, type PointerEvent } from 'react';

type Point = { x: number; y: number };
type Stroke = { width: number; points: Point[] };

/** Bảng luyện viết: mỗi ký tự một ô, toạ độ lưu theo tỉ lệ để đổi kích thước không mất nét */
export default function WritingCanvas({ text, recall }: { text: string; /** viết từ trí nhớ: chữ mẫu chỉ hiện khi đã lật đáp án */ recall?: { reveal: boolean } }) {
  const chars = Array.from(text);
  const cols = Math.min(chars.length, 4);
  const rows = Math.ceil(chars.length / cols);
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const strokes = useRef<Stroke[]>([]);
  const active = useRef<number | null>(null);
  const activeType = useRef('');
  const penSeen = useRef(false);
  const [width, setWidth] = useState(6);
  const [guideOn, setGuide] = useState(true);
  const guide = recall ? recall.reveal : guideOn;
  const [count, setCount] = useState(0);

  const draw = useCallback(() => {
    const canvas = canvasRef.current;
    const ctx = canvas?.getContext('2d');
    if (!canvas || !ctx) return;
    const w = canvas.clientWidth;
    const h = canvas.clientHeight;
    const dpr = window.devicePixelRatio || 1;
    if (canvas.width !== Math.round(w * dpr) || canvas.height !== Math.round(h * dpr)) {
      canvas.width = Math.round(w * dpr);
      canvas.height = Math.round(h * dpr);
    }
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, w, h);
    ctx.lineCap = 'round';
    ctx.lineJoin = 'round';
    ctx.strokeStyle = ctx.fillStyle = getComputedStyle(canvas).color;
    for (const s of strokes.current) {
      ctx.lineWidth = s.width;
      ctx.beginPath();
      if (s.points.length === 1) {
        ctx.arc(s.points[0].x * w, s.points[0].y * h, s.width / 2, 0, Math.PI * 2);
        ctx.fill();
        continue;
      }
      s.points.forEach((p, i) => (i ? ctx.lineTo(p.x * w, p.y * h) : ctx.moveTo(p.x * w, p.y * h)));
      ctx.stroke();
    }
  }, []);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ro = new ResizeObserver(draw);
    ro.observe(canvas);
    const mo = new MutationObserver(draw); // vẽ lại màu mực khi đổi sáng/tối
    mo.observe(document.documentElement, { attributes: true, attributeFilter: ['class'] });
    return () => { ro.disconnect(); mo.disconnect(); };
  }, [draw]);

  const point = (e: { clientX: number; clientY: number }): Point => {
    const r = canvasRef.current!.getBoundingClientRect();
    return { x: (e.clientX - r.left) / r.width, y: (e.clientY - r.top) / r.height };
  };
  const down = (e: PointerEvent<HTMLCanvasElement>) => {
    // Chống tì tay: đã viết bằng bút thì bỏ qua chạm tay; bút đến sau thì bỏ nét do tay tạo ra
    if (e.pointerType === 'pen') {
      penSeen.current = true;
      if (active.current !== null && activeType.current === 'touch') {
        strokes.current.pop();
        active.current = null;
      }
    } else if (e.pointerType === 'touch' && penSeen.current) return;
    if (active.current !== null || e.button !== 0) return;
    active.current = e.pointerId;
    activeType.current = e.pointerType;
    e.currentTarget.setPointerCapture(e.pointerId);
    strokes.current.push({ width, points: [point(e)] });
    draw();
  };
  const move = (e: PointerEvent<HTMLCanvasElement>) => {
    if (active.current !== e.pointerId) return;
    strokes.current[strokes.current.length - 1].points.push(point(e));
    draw();
  };
  const up = (e: PointerEvent<HTMLCanvasElement>) => {
    if (active.current !== e.pointerId) return;
    active.current = null;
    setCount(strokes.current.length);
  };

  return (
    <div className="space-y-3">
      <div className="writing-pad relative mx-auto w-full" style={{ aspectRatio: `${cols} / ${rows}`, maxWidth: `calc(${cols} * var(--cell))` }}>
        <div className="absolute inset-0 grid" style={{ gridTemplateColumns: `repeat(${cols}, 1fr)` }} aria-hidden>
          {Array.from({ length: cols * rows }, (_, i) => (
            <div key={i} className="relative border border-line bg-surface" style={{ containerType: 'inline-size' }}>
              <svg className="absolute inset-0 h-full w-full text-line" viewBox="0 0 100 100" preserveAspectRatio="none">
                <path d="M50 0V100M0 50H100" stroke="currentColor" strokeWidth="0.8" strokeDasharray="3 3" fill="none" />
              </svg>
              {guide && chars[i] && (
                <span lang="ja" className="kaisho absolute inset-0 flex select-none items-center justify-center text-ink/15" style={{ fontSize: '76cqw' }}>
                  {chars[i]}
                </span>
              )}
            </div>
          ))}
        </div>
        <canvas ref={canvasRef} className="absolute inset-0 h-full w-full touch-none text-ink" aria-label={recall ? 'Bảng viết từ trí nhớ' : `Bảng tập viết ${text}`}
          onPointerDown={down} onPointerMove={move} onPointerUp={up} onPointerCancel={up} />
      </div>
      <div className="flex flex-wrap items-center justify-center gap-2">
        <button type="button" className="btn" disabled={!count} onClick={() => { strokes.current.pop(); setCount(strokes.current.length); draw(); }}>
          <Undo2 size={16} /> Hoàn tác
        </button>
        <button type="button" className="btn" disabled={!count} onClick={() => { strokes.current = []; setCount(0); draw(); }}>
          <Eraser size={16} /> Xóa nét
        </button>
        {!recall && (
          <button type="button" className="btn" aria-pressed={guide} onClick={() => setGuide(!guide)}>
            {guide ? <EyeOff size={16} /> : <Eye size={16} />} {guide ? 'Ẩn chữ mẫu' : 'Hiện chữ mẫu'}
          </button>
        )}
        <label className="flex items-center gap-2 text-sm text-muted">
          Nét bút
          <input type="range" min={2} max={16} value={width} onChange={(e) => setWidth(Number(e.target.value))} />
        </label>
      </div>
    </div>
  );
}
