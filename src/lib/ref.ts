import 'server-only';
import fs from 'node:fs';
import path from 'node:path';
import { getKanji, LEVELS, READY } from './data';
import { plainJa } from './text';

/** Danh sách tra cứu N5–N1 từ OpenJLPT (CC BY-SA 4.0, xem src/data/openjlpt/NOTICE.md) */
export const REF_KINDS = { vocab: 'Từ vựng', kanji: 'Kanji', grammar: 'Ngữ pháp' } as const;
export type RefKind = keyof typeof REF_KINDS;

export type Example = { ja: string; furigana?: string; tr: string; vi: boolean };
export type RefItem = {
  id: string;
  /** Chữ hiển thị lớn: từ, chữ Hán hoặc mẫu câu */
  head: string;
  reading: string;
  hanviet: string;
  meaning: string;
  /** true: nghĩa tiếng Việt lấy từ khoá học; false: còn là tiếng Anh */
  vi: boolean;
  details: string[];
  examples: Example[];
};

type Ex = { ja: string; furigana?: string; en: string };
type Vocab = { id: string; word: string; reading: string; meanings: string[]; examples?: Ex[] };
type RefKanji = { character: string; strokes: number; onyomi: string[]; kunyomi: string[]; meanings: string[]; words?: string[] };
type Grammar = { id: string; pattern: string; reading?: string; meaning: string; formation: string; notes?: string; examples: Ex[] };

const read = <T>(...parts: string[]): T => JSON.parse(fs.readFileSync(path.join(process.cwd(), 'src/data', ...parts), 'utf8')) as T;
const source = <T>(kind: RefKind, level: string) => read<T[]>('openjlpt', 'json', kind, `${level}.json`);
const english = (e: Ex): Example => ({ ja: e.ja, furigana: e.furigana, tr: e.en, vi: false });

type CourseGrammar = { id: string; meaning: string; formation: string; example: string; exampleVi: string };
const plain = (s: string) => s.replace(/\[[^\]]*\]/g, '');
type CourseWord = { word: string; reading: string; hanviet: string; meaning: string; example: string; exampleVi: string };

/** Từ đã dạy trong các khoá; bản ghi có âm Hán Việt và ví dụ được ưu tiên */
function courseWords(): Map<string, CourseWord[]> {
  const map = new Map<string, CourseWord[]>();
  const score = (w: CourseWord) => (w.hanviet ? 2 : 0) + (w.example ? 1 : 0);
  for (const w of READY.flatMap((l) => read<CourseWord[]>(l, 'vocab.json'))) {
    map.set(w.word, [...(map.get(w.word) ?? []), w].sort((a, b) => score(b) - score(a)));
  }
  return map;
}

function vocab(level: string): RefItem[] {
  const course = courseWords();
  return source<Vocab>('vocab', level).map((v) => {
    // Cách đọc trùng mặt chữ Hán nghĩa là khoá không ghi cách đọc; khác hẳn thì có thể là từ đồng tự khác nghĩa
    const hit = course.get(v.word)?.find((w) => w.reading === v.reading || !w.reading || w.reading === w.word);
    const own = hit?.example ? [{ ja: plainJa(hit.example), tr: hit.exampleVi, vi: true }] : [];
    return {
      id: v.id, head: v.word, reading: v.reading === v.word ? '' : v.reading, hanviet: hit?.hanviet ?? '',
      meaning: hit?.meaning || v.meanings.join('; '), vi: !!hit?.meaning, details: [],
      examples: own.length ? own : (v.examples ?? []).slice(0, 1).map(english),
    };
  });
}

function kanji(level: string): RefItem[] {
  const course = new Map(READY.flatMap(getKanji).map((k) => [k.char, k]));
  return source<RefKanji>('kanji', level).map((k) => {
    const hit = course.get(k.character);
    return {
      id: k.character, head: k.character, reading: '', hanviet: hit?.hanviet ?? '',
      meaning: hit?.meaning || k.meanings.join('; '), vi: !!hit, examples: [],
      details: [
        `${k.strokes} nét`,
        `On: ${k.onyomi.join('、') || 'không dùng'}`,
        `Kun: ${k.kunyomi.join('、') || 'không dùng'}`,
        ...(k.words?.length ? [`Từ dùng chữ này: ${k.words.slice(0, 6).join('、')}`] : []),
      ],
    };
  });
}

function grammar(level: string): RefItem[] {
  const file = path.join(process.cwd(), 'src/data', level, 'grammar.json');
  const course = new Map((fs.existsSync(file) ? read<CourseGrammar[]>(level, 'grammar.json') : []).map((g) => [g.id, g]));
  return source<Grammar>('grammar', level).map((g) => {
    const hit = course.get(g.id);
    return {
      id: g.id, head: g.pattern, reading: g.reading ?? '', hanviet: '', meaning: hit?.meaning ?? g.meaning, vi: !!hit,
      details: hit ? [`Cách ghép: ${plain(hit.formation)}`] : [`Cách ghép: ${g.formation}`, ...(g.notes ? [g.notes] : [])],
      examples: hit ? [{ ja: plainJa(hit.example), tr: hit.exampleVi, vi: true }] : g.examples.map(english),
    };
  });
}

export const getRef = (level: string, kind: RefKind): RefItem[] => ({ vocab, kanji, grammar })[kind](level);
export const refCounts = (level: string) => (Object.keys(REF_KINDS) as RefKind[]).map((kind) => ({
  kind, label: REF_KINDS[kind], count: source<unknown>(kind, level).length,
}));
export const isLevel = (level: string) => (LEVELS as readonly string[]).includes(level);
