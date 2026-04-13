"use client";

import { logout } from "@/lib/auth";

interface Tile {
  title: string;
  emoji: string;
  gradient: string;
}

const TILES: Tile[] = [
  { title: "My Lessons", emoji: "📚", gradient: "from-amber-300 to-orange-500" },
  { title: "Homework", emoji: "✏️", gradient: "from-pink-400 to-rose-500" },
  { title: "My Grades", emoji: "⭐", gradient: "from-yellow-300 to-amber-500" },
  { title: "Games", emoji: "🎮", gradient: "from-purple-400 to-indigo-500" },
  { title: "Badges", emoji: "🏅", gradient: "from-green-400 to-emerald-500" },
  { title: "Messages", emoji: "💬", gradient: "from-cyan-400 to-blue-500" },
];

export default function StudentDashboardPage() {
  return (
    <main className="min-h-screen bg-gradient-to-br from-yellow-50 via-pink-50 to-indigo-50 p-6">
      <header className="mb-8 flex items-center justify-between">
        <div>
          <p className="text-lg font-bold text-amber-600">Hi superstar! 👋</p>
          <h1 className="text-4xl font-black tracking-tight text-slate-900 sm:text-5xl">
            Ready to learn today?
          </h1>
        </div>
        <button
          onClick={logout}
          className="rounded-full bg-white px-5 py-3 text-base font-bold text-slate-700 shadow-lg hover:bg-slate-50"
        >
          Bye! 👋
        </button>
      </header>

      <section
        aria-label="Activities"
        className="grid grid-cols-2 gap-5 sm:grid-cols-3"
      >
        {TILES.map((tile) => (
          <button
            key={tile.title}
            type="button"
            className={`rounded-3xl bg-gradient-to-br ${tile.gradient} p-6 text-left text-white shadow-xl transition hover:scale-[1.03] focus:outline-none focus:ring-4 focus:ring-white`}
          >
            <div className="text-6xl">{tile.emoji}</div>
            <div className="mt-4 text-2xl font-black sm:text-3xl">
              {tile.title}
            </div>
          </button>
        ))}
      </section>

      <footer className="mt-10 rounded-3xl bg-white/70 p-6 text-center text-lg font-bold text-slate-700 shadow-inner">
        Keep going — you are doing amazing! 🌟
      </footer>
    </main>
  );
}
