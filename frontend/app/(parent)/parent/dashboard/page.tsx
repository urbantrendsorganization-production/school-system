"use client";

import { logout } from "@/lib/auth";

const CARDS = [
  { title: "Today at a glance", body: "Attendance, behaviour, homework and school notices." },
  { title: "Progress", body: "See how each child is doing across subjects." },
  { title: "Fees", body: "Outstanding balances and payment history." },
  { title: "Messages", body: "Chat with teachers and receive school updates." },
];

export default function ParentDashboardPage() {
  return (
    <main className="min-h-screen bg-rose-50/40 p-8">
      <header className="mb-8 flex items-center justify-between">
        <div>
          <p className="text-sm font-semibold uppercase tracking-wider text-parent">
            Parent Portal
          </p>
          <h1 className="text-3xl font-black text-slate-900">Family dashboard</h1>
        </div>
        <button
          onClick={logout}
          className="rounded-lg bg-white px-4 py-2 text-sm font-medium text-slate-700 shadow hover:bg-white/80"
        >
          Sign out
        </button>
      </header>

      <section className="grid grid-cols-1 gap-4 md:grid-cols-2">
        {CARDS.map((card) => (
          <article
            key={card.title}
            className="rounded-2xl bg-white p-6 shadow"
          >
            <h2 className="text-lg font-bold text-slate-900">{card.title}</h2>
            <p className="mt-2 text-sm text-slate-600">{card.body}</p>
          </article>
        ))}
      </section>
    </main>
  );
}
