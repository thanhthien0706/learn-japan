'use client';
import { useEffect, useMemo, useState } from 'react';
import { kanaList, type Kana } from './kana';
import type { Progress } from './progress';
import { buildQueue, dateKey } from './srs';
import type { Cards, Kanji, WordCard } from './types';

export type Card = { id: string } & (
  | { kind: 'kana'; kana: Kana }
  | { kind: 'word'; word: WordCard }
  | { kind: 'kanji' | 'write'; kanji: Kanji }
  | { kind: 'quiz'; item: Cards['quizzes'][number] }
);

/** Thẻ đã mở khoá: thuộc bài đã hoàn thành (theo thứ tự hoàn thành) và các câu từng làm sai */
export function unlocked(level: string, cards: Cards, progress: Progress): Map<string, Card> {
  const deck = new Map<string, Card>();
  const add = (c: Card) => { if (!deck.has(c.id)) deck.set(c.id, c); };
  for (const item of cards.quizzes) {
    const id = `${level}:q:${item.quiz.id}`;
    if (progress.srs[id]) add({ id, kind: 'quiz', item });
  }
  const done = Object.entries(progress.done).sort((a, b) => a[1].localeCompare(b[1]));
  for (const [key] of done) {
    const [lv, type, name, groups] = key.split(':');
    if (lv !== level) continue;
    if (type === 'kana' && (name === 'hiragana' || name === 'katakana') && groups) {
      for (const kana of kanaList(name, groups.split('+'))) add({ id: `${level}:c:${kana.char}`, kind: 'kana', kana });
    }
    if (type !== 'lesson') continue;
    for (const word of cards.words) if (word.lessons.includes(name)) add({ id: `${level}:w:${word.key}`, kind: 'word', word });
    for (const kanji of cards.kanji) {
      if (kanji.lesson !== name) continue;
      add({ id: `${level}:k:${kanji.char}`, kind: 'kanji', kanji });
      add({ id: `${level}:r:${kanji.char}`, kind: 'write', kanji });
    }
  }
  return deck;
}

export function useDeck(level: string, progress: Progress) {
  const [cards, setCards] = useState<Cards | null>(null);
  const [error, setError] = useState(false);
  useEffect(() => {
    let alive = true;
    fetch(`/${level}/cards.json`)
      .then((r) => (r.ok ? r.json() : Promise.reject(new Error(String(r.status)))))
      .then((c: Cards) => alive && setCards(c))
      .catch(() => alive && setError(true));
    return () => { alive = false; };
  }, [level]);
  return useMemo(() => {
    if (!cards) return { ready: false as const, error };
    const deck = unlocked(level, cards, progress);
    const queue = buildQueue([...deck.keys()], progress.srs, dateKey(new Date()));
    return { ready: true as const, error, deck, queue };
  }, [cards, error, level, progress]);
}
