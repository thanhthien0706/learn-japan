import 'server-only';
import fs from 'node:fs';
import path from 'node:path';
import type { Day, Lesson, LessonMeta, Kanji } from './types';

export const LEVELS = ['n5', 'n4', 'n3', 'n2', 'n1'] as const;
/** Cấp độ đã có tài liệu */
export const READY = ['n5', 'n4', 'n3', 'n2'];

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
    'Từ vựng, Kanji và ngữ pháp N3 theo danh sách OpenJLPT (1.659 từ, 387 chữ, 101 mẫu); đây là ước lượng của cộng đồng, không phải danh sách chính thức của JLPT.',
    'Đã thêm 740 từ ngoài danh sách OpenJLPT (gắn thẻ "Từ bổ sung") để cả ba cấp đạt khoảng 3.700 từ, ngang ước tính không chính thức cho N3. Số từ này do trợ lý chọn trong JMdict theo độ thông dụng, chỉ dùng chữ Hán đã học, chưa có giáo viên soát. Chữ Kanji còn 640 so với ước tính khoảng 650 (thiếu khoảng 10 chữ), nên đọc thêm khi gặp chữ lạ.',
    'Nghĩa và ví dụ tiếng Việt, âm Hán Việt do trợ lý soạn, chưa có giáo viên soát. Câu ví dụ có thể dùng từ hoặc mẫu câu chưa học tới.',
    'Bài đọc, bài nghe và đề thi thử chưa được chỉnh theo danh sách từ mới.',
    'Đề thi: 3 đề đầy đủ và các bài công việc do trợ lý soạn, chưa có người bản ngữ hay giáo viên soát. Đoạn đọc ngắn hơn đề thật.',
    'Nên làm thêm đề chính thức mẫu trên jlpt.jp trước khi đăng ký thi.',
  ],
  n2: [
    'Từ vựng, Kanji và ngữ pháp N2 theo đúng danh sách OpenJLPT (1.778 từ, 398 chữ, 123 mẫu); đây là ước lượng của cộng đồng, không phải danh sách chính thức của JLPT.',
    'Bốn cấp cộng lại khoảng 5.480 từ và 1.040 chữ, trong khi ước tính không chính thức cho N2 là khoảng 6.000 từ và 1.000 chữ, nên còn thiếu khoảng 520 từ cần đọc thêm ngoài khoá.',
    'Nghĩa và ví dụ tiếng Việt, âm Hán Việt do trợ lý soạn, chưa có giáo viên soát. Câu ví dụ có thể dùng từ hoặc mẫu câu chưa học tới.',
    'Mới có 1 đề thi thử đầy đủ (các khoá trước có 3 đề). Bài đọc chỉ 10 đoạn ngắn, bài nghe 6 bài luyện, công việc 8 bài, đều do trợ lý soạn, ngắn và dễ hơn đề thật.',
    'Âm thanh là giọng máy (macOS), giọng và nhịp chưa tự nhiên như người thật; chưa có file nghe của đề chính thức.',
    'Đề thật gộp chữ - từ vựng - ngữ pháp - đọc hiểu trong 105 phút; ở đây chia 35 + 70 phút để chấm điểm từng phần.',
    'Cần làm thêm đề chính thức mẫu trên jlpt.jp và đề N2 của sách luyện thi, vì kỳ thi N2 dài và dùng nhiều văn bản dài hơn trong khoá.',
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
