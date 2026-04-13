"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { AxiosError } from "axios";

import { dashboardPathForRole, login } from "@/lib/auth";
import type { Role } from "@/types";

interface PortalCard {
  role: Role;
  title: string;
  tagline: string;
  gradient: string;
  ring: string;
  emoji: string;
}

const PORTALS: PortalCard[] = [
  {
    role: "student",
    title: "Student",
    tagline: "Let's learn something fun today!",
    gradient: "from-amber-300 to-orange-500",
    ring: "ring-amber-400",
    emoji: "🎒",
  },
  {
    role: "teacher",
    title: "Teacher",
    tagline: "Plan, teach, and track progress.",
    gradient: "from-emerald-400 to-teal-600",
    ring: "ring-emerald-400",
    emoji: "📘",
  },
  {
    role: "parent",
    title: "Parent",
    tagline: "Stay close to your child's journey.",
    gradient: "from-pink-400 to-rose-600",
    ring: "ring-pink-400",
    emoji: "👨‍👩‍👧",
  },
  {
    role: "admin",
    title: "Admin",
    tagline: "Run the whole academy from one place.",
    gradient: "from-indigo-500 to-violet-700",
    ring: "ring-indigo-400",
    emoji: "🛠️",
  },
];

export default function LoginPage() {
  const router = useRouter();
  const [selectedRole, setSelectedRole] = useState<Role | null>(null);
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState<string | null>(null);

  async function handleSubmit(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();
    setError(null);

    if (!selectedRole) {
      setError("Please choose a portal above.");
      return;
    }
    if (!username.trim() || !password) {
      setError("Username and password are required.");
      return;
    }

    setSubmitting(true);
    try {
      const data = await login({ username: username.trim(), password });
      if (data.user.role !== selectedRole) {
        setError(
          `This account is a ${data.user.role}, not a ${selectedRole}. Please pick the correct portal.`,
        );
        return;
      }
      router.push(dashboardPathForRole(data.user.role));
    } catch (err) {
      const axiosErr = err as AxiosError<{ detail?: string }>;
      setError(
        axiosErr.response?.data?.detail ??
          "Login failed. Check your credentials and try again.",
      );
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <main className="min-h-screen bg-gradient-to-br from-slate-50 to-slate-200 px-6 py-12">
      <div className="mx-auto max-w-5xl">
        <header className="mb-10 text-center">
          <p className="text-sm font-semibold uppercase tracking-wider text-brand">
            urbantrends.dev
          </p>
          <h1 className="mt-2 text-4xl font-black tracking-tight text-slate-900">
            Welcome to AcademyOS
          </h1>
          <p className="mt-2 text-slate-600">
            Choose your portal and sign in to continue.
          </p>
        </header>

        <section
          aria-label="Portal selector"
          className="mb-10 grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4"
        >
          {PORTALS.map((portal) => {
            const isSelected = selectedRole === portal.role;
            return (
              <button
                key={portal.role}
                type="button"
                onClick={() => setSelectedRole(portal.role)}
                className={`group rounded-3xl bg-gradient-to-br ${portal.gradient} p-6 text-left text-white shadow-lg transition hover:scale-[1.02] focus:outline-none focus:ring-4 ${portal.ring} ${
                  isSelected ? `ring-4 ${portal.ring}` : ""
                }`}
                aria-pressed={isSelected}
              >
                <div className="text-4xl">{portal.emoji}</div>
                <div className="mt-4 text-2xl font-bold">{portal.title}</div>
                <div className="mt-1 text-sm text-white/90">
                  {portal.tagline}
                </div>
              </button>
            );
          })}
        </section>

        <form
          onSubmit={handleSubmit}
          className="mx-auto max-w-md rounded-2xl bg-white p-8 shadow-xl"
          noValidate
        >
          <h2 className="mb-6 text-xl font-bold text-slate-900">
            {selectedRole
              ? `Sign in as ${selectedRole}`
              : "Sign in to your account"}
          </h2>

          <label className="mb-4 block">
            <span className="mb-1 block text-sm font-medium text-slate-700">
              Username
            </span>
            <input
              type="text"
              value={username}
              onChange={(e) => setUsername(e.target.value)}
              autoComplete="username"
              className="w-full rounded-lg border border-slate-300 px-4 py-2 focus:border-brand focus:outline-none focus:ring-2 focus:ring-brand/30"
              required
            />
          </label>

          <label className="mb-2 block">
            <span className="mb-1 block text-sm font-medium text-slate-700">
              Password
            </span>
            <input
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              autoComplete="current-password"
              className="w-full rounded-lg border border-slate-300 px-4 py-2 focus:border-brand focus:outline-none focus:ring-2 focus:ring-brand/30"
              required
            />
          </label>

          {error && (
            <div
              role="alert"
              className="mt-4 rounded-lg bg-red-50 px-4 py-3 text-sm text-red-700"
            >
              {error}
            </div>
          )}

          <button
            type="submit"
            disabled={submitting}
            className="mt-6 w-full rounded-lg bg-brand px-4 py-3 font-semibold text-white shadow-md transition hover:bg-brand-dark disabled:cursor-not-allowed disabled:opacity-60"
          >
            {submitting ? "Signing in..." : "Sign in"}
          </button>

          <p className="mt-6 text-center text-sm text-slate-500">
            Powered by AcademyOS — urbantrends.dev
          </p>
        </form>
      </div>
    </main>
  );
}
