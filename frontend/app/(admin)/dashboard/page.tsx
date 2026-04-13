"use client";

import Link from "next/link";

import { logout } from "@/lib/auth";

const ADMIN_TILES = [
  { title: "Students", count: "—", href: "#", description: "Manage enrolment, classes and admission records." },
  { title: "Teachers", count: "—", href: "#", description: "Staff directory, assignments, workload." },
  { title: "Classes", count: "—", href: "#", description: "Cohorts and homerooms by academic year." },
  { title: "Subjects", count: "—", href: "#", description: "Curriculum, per-class subject plans." },
  { title: "Terms", count: "—", href: "#", description: "Academic calendar and current term." },
  { title: "Parents", count: "—", href: "#", description: "Guardian accounts and children links." },
];

export default function AdminDashboardPage() {
  return (
    <main className="min-h-screen bg-slate-100 p-8">
      <header className="mb-8 flex items-center justify-between">
        <div>
          <p className="text-sm font-semibold uppercase tracking-wider text-admin">
            Admin Portal
          </p>
          <h1 className="text-3xl font-black text-slate-900">
            Academy Command Centre
          </h1>
        </div>
        <button
          onClick={logout}
          className="rounded-lg bg-white px-4 py-2 text-sm font-medium text-slate-700 shadow hover:bg-slate-50"
        >
          Sign out
        </button>
      </header>

      <section className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
        {ADMIN_TILES.map((tile) => (
          <Link
            key={tile.title}
            href={tile.href}
            className="rounded-2xl bg-white p-6 shadow transition hover:shadow-lg"
          >
            <div className="flex items-baseline justify-between">
              <h2 className="text-lg font-bold text-slate-900">{tile.title}</h2>
              <span className="text-2xl font-black text-admin">{tile.count}</span>
            </div>
            <p className="mt-2 text-sm text-slate-600">{tile.description}</p>
          </Link>
        ))}
      </section>
    </main>
  );
}
