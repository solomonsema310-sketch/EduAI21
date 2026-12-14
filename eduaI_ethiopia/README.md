# 🇪🇹 EduAI Ethiopia — Backend Engine

> **Intelligent Educational Backend for the Ethiopian National Curriculum (Grades 8–12)**  
> Built with FastAPI, SQLAlchemy 2.0, Pydantic v2, Google Gemini LLM integration, and an Actor-based Role Permission System.

---

## 📌 Architecture Overview

EduAI Ethiopia provides a full-featured, secure, and resilient backend designed for Ethiopian primary and secondary education. The platform supports Grades 8, 9, 10, 11, and 12 with official curriculum standards, automated examination grading, offline-aware student credentials, and a Gemini AI-powered learning buddy.

```
eduaI_ethiopia/
├── actors/              # Actor-based Role Permission System (RBAC)
│   ├── base_actor.py    # BaseActor abstract class with permission checks
│   ├── actor_factory.py # Factory resolving users to domain actors
│   ├── user_actors/     # Student, Teacher, Parent, School Admin, Guest, Content Creator
│   └── admin_actors/    # System Admin, Education, Finance, Support, Marketing, Content
├── ai/                  # AI and Machine Learning Capabilities
│   ├── gemini_client.py # Google Gemini 1.5/2.0 API client with curriculum fallbacks
│   ├── tutor.py         # Conversational AITutor with memory and subject detection
│   ├── question_generator.py # Automated exam question generation engine
│   └── analytics.py     # Student progress, engagement metrics, and class analytics
├── api/                 # FastAPI HTTP Routing & Middlewares
│   ├── routes/          # auth, course, exam, ai, user, admin route controllers
│   └── middlewares/     # JWT authentication, exception handlers, rate limiters
├── config/              # Application settings, database config, environment vars
├── database/            # SQLAlchemy database engine, repositories, additive migrations
│   ├── connection.py    # Engine & SessionLocal setup (SQLite / PostgreSQL)
│   ├── migrations.py    # Additive idempotent schema migration runner
│   └── repositories.py  # Generic and domain-specific database repositories
├── models/              # Declarative SQLAlchemy database schemas
│   ├── user.py          # Users, profiles, student credentials, password hashes
│   ├── course.py        # Courses, chapters, lessons, enrollments, progress
│   ├── quiz.py          # Quizzes, questions, attempts, student answers, feedback
│   ├── payment.py       # Tuition, mobile payments (Telebirr, CBE Birr)
│   └── notification.py # In-app and push notifications
├── services/            # Pure domain business logic & services
├── utils/               # Constants, Ethiopian phone validation, string helpers
├── curriculum_catalog.py # Complete Ethiopian K-12 curriculum catalog
├── seed_curriculum.py   # Database seeder for courses, lessons, and national exams
└── tests/               # 70+ comprehensive unit, integration, and actor tests
```

---

## 🚀 Quickstart

### 1. Prerequisites
- Python 3.10+ (recommended: Python 3.12 or 3.14)
- Virtual environment in root (`.venv`)

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Database Migration & Curriculum Seeding
The backend uses an additive SQLite migration mechanism that safely preserves existing student data while adding all required columns.

```bash
# Run schema migrations
python database/migrations.py

# Seed Grade 8 - 12 Ethiopian Curriculum & National Model Exams
python seed_curriculum.py
```

### 4. Start the Backend Server
```bash
python main.py
# Server starts at: http://127.0.0.1:8000
# OpenAPI Docs at:  http://127.0.0.1:8000/docs
```

---

## 🔑 Key Features

### 1. Ethiopian Curriculum Catalog (Grades 8–12)
- **Grade 8**: Ministry Model Exams, Mathematics (Rational Numbers & Geometry), General Science, English, Amharic, IT, Civics.
- **Grade 9 & 10**: EGSECE National Exam Preparation, Physics (Kinematics & Dynamics), Chemistry (Atomic Structure & Bonding), Biology (Cell Biology & Genetics), History, Geography, Economics.
- **Grade 11 & 12**: EUEE (Ethiopian University Entrance Examination) Natural Science & Social Science streams, Advanced Calculus, Organic Chemistry, Electromagnetism, Endemic Flora & Fauna.

### 2. Actor-Based Role-Based Access Control (RBAC)
Every authenticated request is mapped to a domain actor with explicit permission methods:
- `StudentActor`: Enrolls in courses, takes exams, tracks own grades, interacts with AI tutor.
- `TeacherActor`: Creates courses, publishes lessons, reviews student quiz results.
- `SchoolAdminActor`: Manages school-level teachers, schedules, and analytics.
- `SystemAdminActor`: Full administrative governance, user audit, system configuration.

### 3. Gemini AI Learning Buddy
- Direct integration with Google Gemini LLMs (`gemini-1.5-flash`, `gemini-2.0-flash`).
- Intelligent built-in curriculum fallback that answers questions offline when an API key is not configured or network access is restricted.
- Culturally and geographically attuned examples (GERD, Rift Valley, Semien Mountains, Adwa heritage, Ethiopian coffee trade).

---

## 🧪 Testing & Verification

Run the test suite (70 tests passing):
```bash
pytest tests -v
```

Run compilation check:
```bash
python -m compileall -q actors ai api config database middleware models services utils tests main.py
```
