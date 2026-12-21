import 'server-only';
import fs from 'node:fs';
import path from 'node:path';
import type { Day, Lesson, LessonMeta, Kanji } from './types';

export const LEVELS = ['n5', 'n4', 'n3', 'n2', 'n1'] as const;
/** Cấp độ đã có tài liệu */
export const READY = ['n5', 'n4', 'n3'];

/** Phần còn thiếu của từng cấp, hiện trên trang lộ trình để người học tự bổ sung */
export const GAPS: Record<string, string[]> = {
  n5: [
    'Từ vựng, Kanji và ngữ pháp theo đúng danh sách OpenJLPT (674 từ, 84 chữ, 81 mẫu); đây là ước lượng của cộng đồng, không phải danh sách chính thức của JLPT.',
    'Phần tiếng Việt do trợ lý soạn hoặc lấy từ tài liệu cũ, chưa có giáo viên soát.',
  ],
  n4: [
    'Từ vựng, Kanji và ngữ pháp theo đúng danh sách OpenJLPT (630 từ, 169 chữ, 98 mẫu); đây là ước lượng của cộng đồng, không phải danh sách chính thức của JLPT.',
    'Phần tiếng Việt do trợ lý soạn hoặc lấy từ tài liệu cũ, chưa có giáo viên soát.',
    'Bài đọc, bài nghe và đề thi thử chưa được chỉnh theo danh sách từ mới.',
  ],
  n3: [
    'Kanji: khoá có 165 chữ N3 (cộng N5, N4 là khoảng 430 chữ có bài học), trong khi ước tính không chính thức cho N3 là khoảng 650 chữ.',
    'Từ vựng: cả ba cấp có khoảng 1.560 từ (đã bỏ các từ không có trong OpenJLPT), trong khi ước tính không chính thức cho N3 là khoảng 3.700 từ.',
    'Đề thi: 3 đề đầy đủ và các bài công việc do trợ lý soạn, chưa có người bản ngữ hay giáo viên soát. Đoạn đọc ngắn hơn đề thật.',
    'Nên làm thêm đề chính thức mẫu trên jlpt.jp trước khi đăng ký thi.',
  ],
};

function read<T>(...parts: string[]): T {
  return JSON.parse(fs.readFileSync(path.join(process.cwd(), 'src/data', ...parts), 'utf8')) as T;
}

/** Thời gian thêm cho nhiệm vụ luyện nói của mỗi ngày */
const SPEAK_MINUTES = 10;

export const getPlan = (level: string): Day[] => (READY.includes(level)
  ? read<Day[]>(level, 'plan.json').map((d) => ({ ...d, minutes: d.minutes + SPEAK_MINUTES, tasks: [...d.tasks, { type: 'speak' as const }] }))
  : []);
export const getIndex = (level: string): LessonMeta[] => (READY.includes(level) ? read<LessonMeta[]>(level, 'index.json') : []);
export const getKanji = (level: string): Kanji[] => (READY.includes(level) ? read<Kanji[]>(level, 'kanji.json') : []);
export const getLesson = (level: string, id: string): Lesson => read<Lesson>(level, 'lessons', `${id}.json`);
