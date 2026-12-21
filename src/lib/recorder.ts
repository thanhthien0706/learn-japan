'use client';
import { useCallback, useEffect, useRef, useState } from 'react';

/** Một lần ghi tối đa bao nhiêu giây (đủ cho một câu hoặc một đoạn hội thoại ngắn) */
export const MAX_SECONDS = 30;
export type RecState = 'idle' | 'recording' | 'ready' | 'error';

/** Chỉ một chỗ được ghi âm tại một thời điểm: bắt đầu chỗ mới thì dừng chỗ đang ghi */
let stopActive: (() => void) | null = null;

function mimeType(): string {
  if (typeof MediaRecorder === 'undefined') return '';
  return ['audio/webm;codecs=opus', 'audio/webm', 'audio/mp4', 'audio/ogg;codecs=opus'].find((t) => MediaRecorder.isTypeSupported(t)) ?? '';
}

/** Lời nhắn dễ hiểu cho từng lỗi xin quyền micro */
export function micError(e: unknown): string {
  const name = e instanceof DOMException ? e.name : '';
  if (name === 'NotAllowedError' || name === 'SecurityError') return 'Bạn chưa cho phép dùng micro. Bấm biểu tượng ổ khóa cạnh thanh địa chỉ, chọn cho phép micro rồi thử lại.';
  if (name === 'NotFoundError' || name === 'OverconstrainedError') return 'Không tìm thấy micro trên thiết bị. Hãy cắm micro hoặc tai nghe có micro rồi thử lại.';
  if (name === 'NotReadableError' || name === 'AbortError') return 'Micro đang được ứng dụng khác sử dụng. Hãy đóng ứng dụng đó rồi thử lại.';
  return 'Không mở được micro. Hãy kiểm tra quyền truy cập micro của trình duyệt.';
}

/** Ghi âm bằng micro. Bản ghi chỉ nằm trong bộ nhớ của trình duyệt, không gửi đi đâu và mất khi tải lại trang. */
export function useRecorder(onDone?: () => void) {
  const [state, setState] = useState<RecState>('idle');
  const [url, setUrl] = useState<string | null>(null);
  const [seconds, setSeconds] = useState(0);
  const [error, setError] = useState('');
  const recorder = useRef<MediaRecorder | null>(null);
  const stream = useRef<MediaStream | null>(null);
  const timer = useRef<ReturnType<typeof setInterval> | undefined>(undefined);
  const urlRef = useRef<string | null>(null);
  const doneRef = useRef(onDone);
  useEffect(() => { doneRef.current = onDone; });

  const release = useCallback(() => {
    clearInterval(timer.current);
    stream.current?.getTracks().forEach((t) => t.stop());
    stream.current = null;
    recorder.current = null;
  }, []);

  const fail = useCallback((message: string) => { setError(message); setState('error'); }, []);

  const start = useCallback(async () => {
    stopActive?.();
    setError('');
    if (!window.isSecureContext) return fail('Ghi âm chỉ hoạt động khi mở trang bằng https hoặc localhost.');
    if (!navigator.mediaDevices?.getUserMedia || typeof MediaRecorder === 'undefined') {
      return fail('Trình duyệt này chưa hỗ trợ ghi âm. Hãy dùng Chrome, Edge, Firefox hoặc Safari bản mới.');
    }
    // Dừng mọi âm thanh đang phát để micro không thu lại tiếng mẫu
    document.querySelectorAll('audio').forEach((a) => a.pause());
    window.speechSynthesis?.cancel();
    let media: MediaStream;
    try {
      media = await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: true, noiseSuppression: true } });
    } catch (e) {
      return fail(micError(e));
    }
    let rec: MediaRecorder;
    try {
      const mime = mimeType();
      rec = new MediaRecorder(media, mime ? { mimeType: mime } : undefined);
    } catch {
      media.getTracks().forEach((t) => t.stop());
      return fail('Không bắt đầu ghi âm được trên trình duyệt này.');
    }
    const chunks: Blob[] = [];
    const mine = () => { if (rec.state === 'recording') rec.stop(); };
    stream.current = media;
    recorder.current = rec;
    stopActive = mine;
    rec.ondataavailable = (e) => { if (e.data.size) chunks.push(e.data); };
    rec.onerror = () => { release(); fail('Ghi âm bị gián đoạn. Hãy thử lại.'); };
    rec.onstop = () => {
      if (stopActive === mine) stopActive = null;
      release();
      if (!chunks.length) return fail('Không thu được âm thanh. Hãy kiểm tra micro rồi thử lại.');
      if (urlRef.current) URL.revokeObjectURL(urlRef.current);
      urlRef.current = URL.createObjectURL(new Blob(chunks, { type: rec.mimeType || 'audio/webm' }));
      setUrl(urlRef.current);
      setState('ready');
      doneRef.current?.();
    };
    rec.start();
    setSeconds(0);
    setState('recording');
    const t0 = Date.now();
    timer.current = setInterval(() => {
      const s = Math.floor((Date.now() - t0) / 1000);
      setSeconds(s);
      if (s >= MAX_SECONDS) mine();
    }, 250);
  }, [fail, release]);

  const stop = useCallback(() => { if (recorder.current?.state === 'recording') recorder.current.stop(); }, []);

  useEffect(() => () => {
    // Rời trang giữa chừng: nhả micro và bỏ bản ghi, không gọi lại các hàm đã gỡ
    const r = recorder.current;
    if (r) { r.onstop = null; r.ondataavailable = null; r.onerror = null; if (r.state === 'recording') r.stop(); }
    clearInterval(timer.current);
    stream.current?.getTracks().forEach((t) => t.stop());
    if (urlRef.current) URL.revokeObjectURL(urlRef.current);
    if (stopActive && r) stopActive = null;
  }, []);

  return { state, url, seconds, error, start, stop };
}
