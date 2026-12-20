import Dashboard from '@/components/Dashboard';
import { getPlan, LEVELS } from '@/lib/data';
import { taskKey } from '@/lib/types';

export default function Home() {
  const levels = LEVELS.map((level) => ({
    level,
    days: getPlan(level).map((d) => ({ day: d.day, title: d.title, keys: d.tasks.map((t) => taskKey(level, d.day, t)) })),
  }));
  return <Dashboard levels={levels} />;
}
