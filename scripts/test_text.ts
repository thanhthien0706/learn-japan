import assert from 'node:assert/strict';
import { test } from 'node:test';
import { pickSentences, plainJa, sentencesOf, spoken } from '../src/lib/text.ts';

test('bỏ furigana và thẻ HTML, giữ chữ gốc', () => {
  assert.equal(plainJa('<ruby>靴<rt>くつ</rt></ruby>を<ruby>脱<rt>ぬ</rt></ruby>がないで、<strong>そのまま</strong>入ってください。'), '靴を脱がないで、そのまま入ってください。');
});

test('bỏ nút phát âm và giải mã ký tự đặc biệt', () => {
  assert.equal(plainJa('A &amp; B<button type="button" class="say">Nghe</button> &lt;ok&gt;'), 'A & B <ok>');
});

test('gộp khoảng trắng thừa', () => {
  assert.equal(plainJa('  こんにちは \n  <span>世界</span>  '), 'こんにちは 世界');
});

test('lời thoại: bỏ nhãn người nói nhưng giữ nội dung', () => {
  assert.equal(spoken('<strong>女：</strong><ruby>大家<rt>おおや</rt></ruby>さん、こんにちは。'), '大家さん、こんにちは。');
  assert.equal(spoken('<strong>男:</strong>はい。'), 'はい。');
});

test('không bỏ chữ in đậm không phải nhãn người nói', () => {
  assert.equal(spoken('これは<strong>大切</strong>です。'), 'これは大切です。');
});

test('lấy ví dụ ngữ pháp kèm nghĩa, bỏ mẫu câu và tiếng Việt', () => {
  const html = '<div lang="ja"><ruby>窓<rt>まど</rt></ruby>が 割れて います。</div><div>Mado ga warete imasu.</div><div>Cửa sổ bị vỡ.</div>'
    + '<div lang="ja">N が 〜ています。</div><div>Đây là tiếng Việt.</div>'
    + '<span>お茶は飲みます。</span><br><button type="button" class="say">Nghe</button>';
  const found = sentencesOf({ id: 'x', title: 'x', category: 'grammar', blocks: [{ t: 'html', html }] });
  assert.deepEqual(found.map((s) => [s.text, s.vi]), [['窓が 割れて います。', 'Cửa sổ bị vỡ.'], ['お茶は飲みます。', '']]);
});

test('chọn câu hôm nay trước, thiếu thì bù câu cũ, không trùng', () => {
  const s = (text: string) => ({ text, html: text, vi: '' });
  assert.deepEqual(pickSentences([s('a'), s('a'), s('b')], [s('b'), s('c'), s('d'), s('e')], 4).map((x) => x.text), ['a', 'b', 'c', 'd']);
  assert.equal(pickSentences(Array.from({ length: 30 }, (_, i) => s(String(i))), [s('z')], 10).length, 10);
});

test('lời thoại nghe: bỏ câu xướng đề, bản dịch lệch dòng thì không dùng', () => {
  const found = sentencesOf({ id: 'x', title: 'x', category: 'listening', blocks: [{
    t: 'listen', title: 'x', audio: 'x', image: null, situation: '',
    lines: ['質問：なにを しますか。', '<strong>女：</strong>映画を 見ませんか。', '１．おかえりなさい。'], vi: ['Nữ: Xem phim không?'],
  }] });
  assert.deepEqual(found.map((s) => [s.text, s.vi]), [['映画を 見ませんか。', '']]);
});
