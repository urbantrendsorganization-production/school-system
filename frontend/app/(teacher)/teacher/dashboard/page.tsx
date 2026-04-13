"use client";

import { logout } from "@/lib/auth";

const SECTIONS = [
  { title: "My Classes", body: "View rosters, attendance and homeroom tools." },
  { title: "Lesson Builder", body: "Plan lessons and share materials with students." },
  { title: "Assignments", body: "Create, distribute and grade assignments." },
  { title: "Gradebook", body: "Continuous assessment and term grades." },
  { title: "Attendance", body: "Daily register for each of your classes." },
  { title: "Messages", body: "Communicate with parents and staff." },
];

export default function TeacherDashboardPage() {
  return (
    <main className="min-h-screen bg-slate-50 p-8">
      <header className="mb-8 flex items-center justify-between">
        <div>
          <p className="text-sm font-semibold uppercase tracking-wider text-teacher">
            Teacher Portal
          </p>
          <h1 className="text-3xl font-black text-slate-900">Good to see you</h1>
        </div>
        <button
          onClick={logout}
          className="rounded-lg bg-white px-4 py-2 text-sm font-medium text-slate-700 shadow hover:bg-slate-100"
        >
          Sign out
        </button>
      </header>

      <section className="grid grid-cols-1 gap-4 md:grid-cols-2 lg:grid-cols-3">
        {SECTIONS.map((section) => (
          <article
            key={section.title}
            className="rounded-2xl border border-emerald-100 bg-white p-6 shadow-sm"
          >
            <h2 className="text-lg font-bold text-slate-900">{section.title}</h2>
            <p className="mt-2 text-sm text-slate-600">{section.body}</p>
          </article>
        ))}
      </section>
    </main>
  );
}
