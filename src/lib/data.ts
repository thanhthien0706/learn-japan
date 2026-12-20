import 'server-only';
import fs from 'node:fs';
import path from 'node:path';
import type { Day, Lesson, LessonMeta, Kanji } from './types';

export const LEVELS = ['n5', 'n4', 'n3', 'n2', 'n1'] as const;
/** Cấp độ đã có tài liệu */
export const READY = ['n5'];

function read<T>(...parts: string[]): T {
  return JSON.parse(fs.readFileSync(path.join(process.cwd(), 'src/data', ...parts), 'utf8')) as T;
}

export const getPlan = (level: string): Day[] => (READY.includes(level) ? read<Day[]>(level, 'plan.json') : []);
export const getIndex = (level: string): LessonMeta[] => (READY.includes(level) ? read<LessonMeta[]>(level, 'index.json') : []);
export const getKanji = (level: string): Kanji[] => (READY.includes(level) ? read<Kanji[]>(level, 'kanji.json') : []);
export const getLesson = (level: string, id: string): Lesson => read<Lesson>(level, 'lessons', `${id}.json`);
