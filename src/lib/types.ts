export type Category = 'vocab' | 'grammar' | 'kanji' | 'reading' | 'listening' | 'mock' | 'guide' | 'work';

/** Phần tính điểm: kiến thức ngôn ngữ, đọc hiểu (chỉ tách riêng từ N3), nghe hiểu */
export type ScoreKey = 'lang' | 'read' | 'listen';
export type QuizBlock = { t: 'quiz'; id: string; q: string; options: { html: string; correct: boolean }[]; explain: string; context?: boolean; score?: ScoreKey };
export type ListenBlock = {
  t: 'listen'; title: string; audio: string; image: { src: string; alt: string } | null;
  situation: string; lines: string[]; vi: string[];
};
export type Word = {
  jp: string; word: string; reading: string; hanviet: string; tags: string[];
  meaning: string; example: string; exampleVi: string; note: string;
};
export type Kanji = {
  char: string; strokes: string; hanviet: string; meaning: string; on: string[]; kun: string[];
  words: { jp: string; meaning: string }[]; notes: Record<string, string>; lesson: string;
};
export type Block =
  | { t: 'html'; html: string }
  | QuizBlock
  | ListenBlock
  /** Mở đầu một phần thi có bấm giờ của đề thi thử đầy đủ */
  | { t: 'section'; title: string; minutes: number; score: ScoreKey }
  | { t: 'words'; items: Word[] }
  | { t: 'kanji'; items: Kanji[] };

export type Lesson = { id: string; title: string; category: Category; blocks: Block[] };
export type LessonMeta = { id: string; title: string; category: Category; quizzes: number; listens: number };

export type KanaTask = { type: 'kana'; script: 'hiragana' | 'katakana'; groups: string[] };
export type Task =
  | { type: 'lesson'; id: string }
  | KanaTask
  | { type: 'speak' }
  | { type: 'review'; lessons: string[]; kana: KanaTask[]; days: number[]; title?: string; words?: number };
export type Day = { day: number; phase: 'kana' | 'core' | 'exam'; title: string; minutes: number; tasks: Task[] };

export const CATEGORY_LABEL: Record<Category, string> = {
  vocab: 'Từ vựng', grammar: 'Ngữ pháp', kanji: 'Kanji', reading: 'Đọc hiểu',
  listening: 'Luyện nghe', mock: 'Đề thi thử', guide: 'Hướng dẫn', work: 'Tiếng Nhật công việc',
};
/** Tên chặng học; N5 có thêm chặng bảng chữ cái nên số thứ tự khác các cấp sau */
export function phaseLabel(level: string, phase: Day['phase']): string {
  const names = { kana: 'Bảng chữ cái', core: `Nền tảng ${level.toUpperCase()}`, exam: 'Luyện đề JLPT' };
  const order: Day['phase'][] = level === 'n5' ? ['kana', 'core', 'exam'] : ['core', 'exam'];
  return `Chặng ${order.indexOf(phase) + 1} · ${names[phase]}`;
}

/** Khoá tiến trình của một nhiệm vụ */
export function taskKey(level: string, day: number, task: Task): string {
  if (task.type === 'lesson') return `${level}:lesson:${task.id}`;
  if (task.type === 'speak') return `${level}:speak:${day}`;
  if (task.type === 'kana') return `${level}:kana:${task.script}:${task.groups.join('+')}`;
  return `${level}:review:${day}`;
}

export type WordCard = Pick<Word, 'jp' | 'word' | 'reading' | 'hanviet' | 'meaning' | 'example' | 'exampleVi'> & { key: string; lessons: string[] };
export type Cards = { words: WordCard[]; kanji: Kanji[]; quizzes: { lesson: string; quiz: QuizBlock; listen: ListenBlock | null }[] };
