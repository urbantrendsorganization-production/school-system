import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "AcademyOS — School Management for Small Academies",
  description:
    "AcademyOS by urbantrends.dev — student, teacher, parent, and admin portals in one place.",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body className="min-h-screen bg-slate-50 text-slate-900">{children}</body>
    </html>
  );
}
