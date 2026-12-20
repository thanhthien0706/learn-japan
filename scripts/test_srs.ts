import assert from 'node:assert/strict';
import { test } from 'node:test';
import { addDays, buildQueue, grade, missed, NEW_PER_DAY, REVIEWS_PER_DAY, type Srs } from '../src/lib/srs.ts';

const T = '2026-12-20';

test('cộng ngày qua tháng, năm', () => {
  assert.equal(addDays('2026-12-31', 1), '2027-01-01');
  assert.equal(addDays('2026-02-27', 3), '2026-03-02');
});

test('nhớ liên tiếp giãn dần 1,3,7,14,30,60 rồi giữ ở 60', () => {
  let s = grade(undefined, true, T);
  const gaps = [s.due];
  for (let i = 0; i < 6; i++) { const day = s.due; s = grade(s, true, day); gaps.push(s.due); assert.ok(s.due > day); }
  assert.deepEqual(gaps.slice(0, 3), [addDays(T, 1), addDays(T, 4), addDays(T, 11)]);
  assert.equal(s.box, 6);
  assert.equal(s.due, addDays(s.last, 60));
});

test('quên thì về đầu, còn trong hàng hôm nay, lần nhớ sau hẹn 1 ngày', () => {
  const s = grade({ box: 4, due: T, last: '2026-12-01', first: '2026-11-01' }, false, T);
  assert.equal(s.box, 0);
  assert.equal(s.due, T);
  assert.equal(grade(s, true, T).due, addDays(T, 1));
});

test('giới hạn thẻ mới mỗi ngày, học rồi thì không cấp thêm', () => {
  const ids = Array.from({ length: 50 }, (_, i) => `n5:w:${i}`);
  const srs: Srs = {};
  const q = buildQueue(ids, srs, T);
  assert.equal(q.length, NEW_PER_DAY);
  for (const id of q) srs[id] = grade(undefined, true, T);
  assert.deepEqual(buildQueue(ids, srs, T), []);
  assert.equal(buildQueue(ids, srs, addDays(T, 1)).length, NEW_PER_DAY * 2);
});

test('giới hạn lượt ôn, thẻ quá hạn lâu nhất đi trước, thẻ vừa quên không bị rớt', () => {
  const ids = Array.from({ length: 150 }, (_, i) => `n5:w:${i}`);
  const srs: Srs = Object.fromEntries(ids.map((id, i) => [id, { box: 1, due: addDays(T, -i), last: '2026-01-01', first: '2026-01-01' }]));
  const q = buildQueue(ids, srs, T);
  assert.equal(q.length, REVIEWS_PER_DAY);
  assert.equal(q[0], 'n5:w:149');
  srs[q[0]] = grade(srs[q[0]], false, T);
  const next = buildQueue(ids, srs, T);
  assert.equal(next.length, REVIEWS_PER_DAY);
  assert.equal(next.at(-1), q[0]);
});

test('câu làm sai ở bài học vào hàng ôn và không ăn vào giới hạn thẻ mới', () => {
  const srs: Srs = { 'n5:q:x': missed(undefined, T) };
  const ids = ['n5:q:x', ...Array.from({ length: 30 }, (_, i) => `n5:w:${i}`)];
  assert.equal(buildQueue(ids, srs, T).length, 1 + NEW_PER_DAY);
});

test('thẻ viết kanji chỉ mở từ ngày sau khi nhớ mặt chữ', () => {
  const ids = ['n5:k:一', 'n5:r:一'];
  assert.deepEqual(buildQueue(ids, {}, T), ['n5:k:一']);
  const srs: Srs = { 'n5:k:一': grade(undefined, true, T) };
  assert.deepEqual(buildQueue(ids, srs, T), []);
  const next = addDays(T, 1);
  assert.deepEqual(buildQueue(ids, srs, next), ['n5:k:一', 'n5:r:一']);
  // ôn thẻ đọc xong (nhớ hay quên) thì thẻ viết vẫn còn trong hàng
  for (const ok of [true, false]) {
    const after = { 'n5:k:一': grade(srs['n5:k:一'], ok, next) };
    assert.ok(buildQueue(ids, after, next).includes('n5:r:一'));
  }
});
