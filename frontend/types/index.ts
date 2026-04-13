// TypeScript types mirroring Django models/serializers.

export type Role = "student" | "teacher" | "parent" | "admin";

export interface User {
  id: string;
  username: string;
  email: string;
  first_name: string;
  last_name: string;
  role: Role;
  phone: string;
  avatar: string | null;
  is_active: boolean;
  date_joined: string;
}

export interface Student {
  id: number;
  user: string;
  user_detail?: User;
  admission_number: string;
  date_of_birth: string; // ISO date
  class_assigned: number | null;
  parent: number | null;
}

export interface Teacher {
  id: number;
  user: string;
  user_detail?: User;
  employee_id: string;
  subjects: number[];
  classes: number[];
}

export interface Parent {
  id: number;
  user: string;
  user_detail?: User;
  children: number[];
}

export interface ClassRoom {
  id: number;
  name: string;
  grade_level: number;
  teacher: number | null;
  academic_year: string;
}

export interface Subject {
  id: number;
  name: string;
  code: string;
  class_assigned: number;
  teacher: number | null;
}

export interface AcademicTerm {
  id: number;
  name: string;
  start_date: string;
  end_date: string;
  academic_year: string;
  is_current: boolean;
}

export interface AuthTokens {
  access: string;
  refresh: string;
}

export interface LoginResponse extends AuthTokens {
  user: User;
}

export interface RegisterPayload {
  username: string;
  email: string;
  password: string;
  password_confirm: string;
  first_name?: string;
  last_name?: string;
  role: Role;
  phone?: string;
}
