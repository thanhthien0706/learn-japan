'use client';
import { useSyncExternalStore } from 'react';
import { dateKey, grade, missed, type Srs } from './srs';

export type Progress = {
  version: 1;
  /** khoá nhiệm vụ → thời điểm hoàn thành */
  done: Record<string, string>;
  /** điểm lần làm gần nhất của từng bài */
  scores: Record<string, { correct: number; total: number }>;
  last: { level: string; day: number } | null;
  /** lịch ôn tập ngắt quãng, theo id thẻ */
  srs: Srs;
};

const KEY = 'nihongo-progress-v1';
const EMPTY: Progress = { version: 1, done: {}, scores: {}, last: null, srs: {} };
let cache: Progress | null = null;
const listeners = new Set<() => void>();

const isRecord = (v: unknown): v is Record<string, unknown> => !!v && typeof v === 'object' && !Array.isArray(v);

/** Kiểm tra dữ liệu đọc từ localStorage hoặc file nhập vào */
export function parseProgress(text: string): Progress {
  const raw: unknown = JSON.parse(text);
  if (!isRecord(raw) || raw.version !== 1 || !isRecord(raw.done)) throw new Error('File không đúng định dạng tiến trình.');
  const done: Progress['done'] = {};
  for (const [k, v] of Object.entries(raw.done)) if (typeof v === 'string') done[k] = v;
  const scores: Progress['scores'] = {};
  if (isRecord(raw.scores)) {
    for (const [k, v] of Object.entries(raw.scores)) {
      if (isRecord(v) && typeof v.correct === 'number' && typeof v.total === 'number') scores[k] = { correct: v.correct, total: v.total };
    }
  }
  const l = raw.last;
  const last = isRecord(l) && typeof l.level === 'string' && /^n[1-5]$/.test(l.level) && Number.isInteger(l.day) && (l.day as number) > 0
    ? { level: l.level, day: l.day as number } : null;
  // File xuất từ bản cũ chưa có srs
  const srs: Srs = {};
  if (isRecord(raw.srs)) {
    for (const [k, v] of Object.entries(raw.srs)) {
      if (isRecord(v) && Number.isInteger(v.box) && (v.box as number) >= 0 && [v.due, v.last, v.first].every((x) => typeof x === 'string')) {
        srs[k] = { box: v.box as number, due: v.due as string, last: v.last as string, first: v.first as string };
      }
    }
  }
  return { version: 1, done, scores, last, srs };
}

function load(): Progress {
  if (cache) return cache;
  try {
    const text = localStorage.getItem(KEY);
    cache = text ? parseProgress(text) : EMPTY;
  } catch {
    cache = EMPTY;
  }
  return cache;
}

function save(next: Progress) {
  cache = next;
  try {
    localStorage.setItem(KEY, JSON.stringify(next));
  } catch {
    alert('Không lưu được tiến trình: bộ nhớ trình duyệt đã đầy hoặc bị chặn.');
  }
  listeners.forEach((f) => f());
}

function subscribe(f: () => void) {
  listeners.add(f);
  const onStorage = (e: StorageEvent) => {
    if (e.key === KEY) { cache = null; f(); }
  };
  window.addEventListener('storage', onStorage);
  return () => { listeners.delete(f); window.removeEventListener('storage', onStorage); };
}

/** Trên server và lần render đầu trả về dữ liệu rỗng nên không lệch hydration */
export const useProgress = () => useSyncExternalStore(subscribe, load, () => EMPTY);

export function setDone(key: string, value: boolean) {
  const p = load();
  if (!!p.done[key] === value) return;
  const done = { ...p.done };
  if (value) done[key] = new Date().toISOString();
  else delete done[key];
  save({ ...p, done });
}
export function setScore(key: string, correct: number, total: number) {
  const p = load();
  save({ ...p, scores: { ...p.scores, [key]: { correct, total } } });
}
export function setLast(level: string, day: number) {
  const p = load();
  if (p.last?.level !== level || p.last.day !== day) save({ ...p, last: { level, day } });
}
export function gradeCard(id: string, ok: boolean) {
  const p = load();
  save({ ...p, srs: { ...p.srs, [id]: grade(p.srs[id], ok, dateKey(new Date())) } });
}
export function addMissed(id: string) {
  const p = load();
  save({ ...p, srs: { ...p.srs, [id]: missed(p.srs[id], dateKey(new Date())) } });
}
export const exportProgress = () => JSON.stringify(load(), null, 2);
export const importProgress = (text: string) => save(parseProgress(text));
