'use client';
let clip: HTMLAudioElement | null = null;
let timer: ReturnType<typeof setTimeout> | undefined;

export function speak(text: string, opts: { rate?: number; onEnd?: () => void } = {}) {
  if (!('speechSynthesis' in window)) { alert('Trình duyệt chưa hỗ trợ đọc tiếng Nhật.'); return; }
  speechSynthesis.cancel();
  const u = new SpeechSynthesisUtterance(text);
  u.lang = 'ja-JP';
  u.rate = opts.rate ?? 0.85;
  if (opts.onEnd) u.onend = opts.onEnd;
  speechSynthesis.speak(u);
}

/** Máy có giọng đọc tiếng Nhật hay không (danh sách giọng có thể nạp chậm) */
export function hasJapaneseVoice(): boolean {
  return 'speechSynthesis' in window && speechSynthesis.getVoices().some((v) => v.lang.toLowerCase().startsWith('ja'));
}

/** Phát một đoạn trong file ghép của trang; lỗi thì dùng giọng đọc của trình duyệt */
export function playClip(src: string, start: number, dur: number, fallback: string) {
  clearTimeout(timer);
  clip?.pause();
  const audio = new Audio(src);
  clip = audio;
  audio.addEventListener('loadedmetadata', () => {
    if (clip !== audio) return;
    audio.currentTime = start;
    audio.play().then(() => { timer = setTimeout(() => audio.pause(), dur * 1000 + 80); }).catch(() => speak(fallback));
  }, { once: true });
  audio.addEventListener('error', () => speak(fallback), { once: true });
}
