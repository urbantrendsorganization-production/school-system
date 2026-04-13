# AcademyOS

**A modern School Management System for small academies, by [urbantrends.dev](https://urbantrends.dev).**

AcademyOS brings students, teachers, parents and administrators together in one place with four purpose-built portals:

- **Student Portal** - Fun, gamified, child-first UX designed for learners aged 6-13.
- **Teacher Portal** - Lesson builder, assignments, gradebook and attendance.
- **Parent Portal** - Daily summaries, progress tracking, fees and messaging.
- **Admin Dashboard** - Full school operations command centre.

---

## Tech Stack

| Layer      | Technology                                           |
|------------|------------------------------------------------------|
| Backend    | Django 5 + Django REST Framework                     |
| Auth       | JWT via `djangorestframework-simplejwt` (role claim) |
| Database   | PostgreSQL 15                                        |
| Frontend   | Next.js 14 (App Router) + Tailwind CSS + TypeScript  |
| HTTP       | Axios with auto-refresh interceptors                 |
| Infra      | Docker Compose (`db`, `backend`, `frontend`)         |

---

## Project Layout

```
school-system/
├── backend/              # Django project `academyos`
│   ├── academyos/        # Settings, URL conf, permissions
│   ├── accounts/         # Custom User model, auth, JWT
│   ├── students/         # Student + Parent profiles
│   ├── teachers/         # Teacher profiles
│   ├── classes/          # Classes / cohorts
│   ├── subjects/         # Subjects tied to classes
│   ├── terms/            # Academic terms
│   ├── requirements.txt
│   ├── manage.py
│   ├── Dockerfile
│   └── .env.example
├── frontend/             # Next.js 14 app
│   ├── app/
│   │   ├── (auth)/login/             # Portal selector + login
│   │   ├── (admin)/dashboard/        # Admin dashboard
│   │   ├── (teacher)/teacher/dashboard/
│   │   ├── (parent)/parent/dashboard/
│   │   └── (student)/student/dashboard/
│   ├── lib/
│   │   ├── api.ts        # Axios instance + JWT interceptors
│   │   └── auth.ts       # login / logout / getUser helpers
│   ├── types/index.ts
│   ├── package.json
│   ├── tailwind.config.ts
│   └── Dockerfile
├── docker-compose.yml
└── README.md
```

---

## Getting Started

### Option A - Docker Compose (recommended)

```bash
# from repo root
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env

docker compose up --build
```

Services:

- Backend API: http://localhost:8000/api/
- Django Admin: http://localhost:8000/admin/
- Frontend: http://localhost:3000/

Create a superuser once the stack is up:

```bash
docker compose exec backend python manage.py createsuperuser
```

### Option B - Local development

**Backend**

```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env          # edit DB credentials as needed
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

**Frontend**

```bash
cd frontend
cp .env.example .env
npm install
npm run dev
```

---

## API Endpoints (Phase 1)

All endpoints are prefixed with `/api/`.

| Method          | Path                 | Auth                | Description                       |
|-----------------|----------------------|---------------------|-----------------------------------|
| POST            | `/auth/register/`    | public              | Register a user with a role       |
| POST            | `/auth/login/`       | public              | Obtain `access` + `refresh` JWTs  |
| POST            | `/auth/refresh/`     | public              | Refresh the access token          |
| GET             | `/auth/me/`          | JWT                 | Return the authenticated user     |
| GET/POST        | `/students/`         | admin               | List / create students            |
| GET/PUT/DELETE  | `/students/{id}/`    | admin               | Student detail                    |
| GET/POST        | `/teachers/`         | admin               | List / create teachers            |
| GET/POST        | `/classes/`          | admin (w) / any (r) | Classes                           |
| GET/POST        | `/subjects/`         | admin (w) / any (r) | Subjects                          |
| GET/POST        | `/terms/`            | admin (w) / any (r) | Academic terms                    |

JWT access tokens include a `role` claim so clients can route portals without an extra round-trip.

---

## MVP Roadmap

- **Phase 1 - Foundation (this release)**
  - Project scaffolding, auth, core models, role-based permissions.
  - Four portal shells with login and dashboard skeletons.
- **Phase 2 - Teacher workflows**
  - Lesson builder, assignments, gradebook, attendance register.
- **Phase 3 - Student experience**
  - Gamified learning, homework submission, badges, in-app messages.
- **Phase 4 - Parent engagement**
  - Daily summary feed, progress reports, fees, guardian messaging.
- **Phase 5 - Admin operations**
  - Enrolment workflows, reporting, bulk import/export, audit log.
- **Phase 6 - Polish & launch**
  - Notifications, mobile-first passes, accessibility audit, deployment hardening.

---

## License

See [`LICENSE`](./LICENSE).
