import Link from "next/link";

export default function HomePage() {
  return (
    <main className="flex min-h-screen flex-col items-center justify-center px-6 py-16 text-center">
      <p className="mb-2 text-sm font-semibold uppercase tracking-wider text-brand">
        urbantrends.dev
      </p>
      <h1 className="mb-4 text-5xl font-black tracking-tight text-slate-900">
        AcademyOS
      </h1>
      <p className="mb-8 max-w-xl text-lg text-slate-600">
        A modern school management system for small academies. One login, four
        portals — for students, teachers, parents, and admins.
      </p>
      <Link
        href="/login"
        className="rounded-full bg-brand px-8 py-3 text-lg font-semibold text-white shadow-lg transition hover:bg-brand-dark"
      >
        Enter AcademyOS
      </Link>
    </main>
  );
}
