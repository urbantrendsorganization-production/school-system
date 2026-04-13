"use client";

import api, { tokenStore, USER_KEY } from "./api";
import type { LoginResponse, RegisterPayload, Role, User } from "@/types";

const isBrowser = (): boolean => typeof window !== "undefined";

export interface LoginCredentials {
  username: string;
  password: string;
}

export async function login(
  credentials: LoginCredentials,
): Promise<LoginResponse> {
  const { data } = await api.post<LoginResponse>("/auth/login/", credentials);
  tokenStore.set(data.access, data.refresh);
  if (isBrowser()) {
    window.localStorage.setItem(USER_KEY, JSON.stringify(data.user));
  }
  return data;
}

export async function register(payload: RegisterPayload): Promise<User> {
  const { data } = await api.post<User>("/auth/register/", payload);
  return data;
}

export function logout(): void {
  tokenStore.clear();
  if (isBrowser()) {
    window.location.href = "/login";
  }
}

export function getUser(): User | null {
  if (!isBrowser()) return null;
  const raw = window.localStorage.getItem(USER_KEY);
  if (!raw) return null;
  try {
    return JSON.parse(raw) as User;
  } catch {
    return null;
  }
}

export function isAuthenticated(): boolean {
  return Boolean(tokenStore.getAccess());
}

export function dashboardPathForRole(role: Role): string {
  switch (role) {
    case "admin":
      return "/dashboard";
    case "teacher":
      return "/teacher/dashboard";
    case "parent":
      return "/parent/dashboard";
    case "student":
      return "/student/dashboard";
    default:
      return "/login";
  }
}
