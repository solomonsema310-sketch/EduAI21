# 🇪🇹 EduAI Ethiopia 21 — National Learning Platform

[![FastAPI](https://img.shields.io/badge/FastAPI-0.143-009688.svg?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Expo](https://img.shields.io/badge/Expo-SDK_58-000020.svg?logo=expo&logoColor=white)](https://expo.dev)
[![React Native](https://img.shields.io/badge/React_Native-0.88-61DAFB.svg?logo=react&logoColor=black)](https://reactnative.dev)
[![TypeScript](https://img.shields.io/badge/TypeScript-Strict-3178C6.svg?logo=typescript&logoColor=white)](https://www.typescriptlang.org)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg?logo=python&logoColor=white)](https://python.org)
[![Gemini AI](https://img.shields.io/badge/Gemini_AI-Curriculum_Trained-8E75B2.svg)](https://ai.google.dev)
[![Health Status](https://img.shields.io/badge/Health_Check-100%25_PASS-success.svg)](check_all.py)

> **EduAI Ethiopia 21** is a premier, full-stack educational ecosystem purpose-built for the Ethiopian National Curriculum (Grades 8 to 12). It unites a high-performance FastAPI service, an elegant Expo/React Native mobile and web client, an offline-aware Gemini AI tutoring companion, and official national model examination simulations.

---

## 🌟 Key Features

| Capability | Description |
|------------|-------------|
| 📚 **Complete Ethiopian Curriculum** | Structured syllabi, chapters, and lessons for **Grades 8, 9, 10, 11, and 12** covering Mathematics, Physics, Chemistry, Biology, General Science, English, Amharic, History, Geography, Economics, Civics, and IT. |
| 📝 **National Model Exam Engine** | Authentic examination simulator for **Grade 8 Ministry**, **Grade 10 EGSECE**, and **Grade 12 EUEE** (Natural Science & Social Science) with instant grading, question breakdown, and review explanations. |
| 🤖 **Gemini AI Learning Buddy** | Real-time AI tutor supporting English, Amharic, and bilingual queries. Grounded in Ethiopian geography, history, and science (GERD, Rift Valley, Semien Mountains, Adwa heritage) with an offline curriculum fallback engine. |
| 🪪 **Digital Student ID & QR Pass** | Official digital credentials featuring national emblem 🇪🇹, verified scholar status, and offline cryptographically verifiable QR codes for school attendance and exam hall check-ins. |
| 📊 **Analytics & Subject Mastery** | Comprehensive learning progress tracker, letter grade badges (`A+`, `A`, `B`, `C`), national exam readiness meter, and subject-by-subject mastery analytics. |
| 🛡️ **Actor-Based RBAC** | Fine-grained actor permission architecture for Students, Teachers, Parents, School Admins, and System Administrators. |

---

## 🏗️ System Architecture

```mermaid
graph TD
    Client["📱 MyFirstApp (Expo / React Native / Web)"]
    API["⚡ FastAPI Backend Engine (Port 8000)"]
    DB[("💾 SQLite Database (eduaI.db)")]
    Gemini["🤖 Google Gemini LLM & Curriculum Fallback"]
    Actors["🛡️ Actor RBAC (Student, Teacher, Admin)"]

    Client -->|REST & JWT Auth| API
    API -->|SQLAlchemy 2.0 ORM| DB
    API -->|Curriculum Queries| Gemini
    API -->|Permission Verification| Actors
```

---

## 📂 Project Organization

```
EduAI21/
├── eduaI_ethiopia/          # FastAPI Backend Service
│   ├── actors/              # Domain actor permission system (Student, Teacher, Admin...)
│   ├── ai/                  # Gemini Client, AITutor, Question Generator, Analytics
│   ├── api/                 # FastAPI routes (auth, courses, exams, ai, users, admin)
│   ├── config/              # App settings and environment configurations
│   ├── database/            # SQLAlchemy database engine, repositories, migrations
│   ├── docs/                # API reference and User Guide
│   ├── models/              # Declarative database schemas
│   ├── services/            # Business service implementations
│   ├── utils/               # Constants, Ethiopian phone validation, string helpers
│   ├── curriculum_catalog.py # Full Ethiopian curriculum catalog definition
│   ├── seed_curriculum.py   # Database seeder for courses and model exams
│   └── tests/               # 70+ automated Pytest suites
│
├── MyFirstApp/              # Cross-Platform Student App (iOS, Android, Web)
│   ├── src/app/             # Expo Router screen controllers
│   │   ├── index.tsx        # Dashboard, Momentum Gauge, AI Subject Launchers
│   │   ├── courses.tsx      # Curriculum browser, syllabus, AI explanations
│   │   ├── exams.tsx        # National Exam simulator & quiz engine
│   │   ├── results.tsx      # Analytics, letter grades, mastery charts
│   │   ├── tutor.tsx        # Gemini AI tutor chat with subject selectors
│   │   ├── explore.tsx      # Official Ethiopian Student Digital ID Pass & QR
│   │   └── _layout.tsx      # Navigation tabs and layout wrapper
│   ├── src/components/      # Reusable UI component library (EduAI Design System)
│   ├── src/contexts/        # Authentication & student session context
│   ├── src/constants/       # Ethiopian-inspired color palette & themes
│   └── src/types/           # TypeScript declaration files
│
├── FIXES/                   # Historical and current quality assurance records
├── check_all.py             # 7-point automated health check script
├── check_all.bat            # Windows one-click health check launcher
├── run_backend.bat          # Launch FastAPI server
├── run_frontend.bat         # Launch Expo student app
└── run_all.bat              # Interactive launcher for all services
```

---

## 🚀 Quick Start Guide

### 1. Verify Everything in One Command
Run the comprehensive 7-point health check from root:
```powershell
.\check_all.bat
# or
.venv\Scripts\python.exe check_all.py
```
> Expected output: **ALL CHECKS PASSED (7 / 7)!**

### 2. Start the Backend API
```powershell
.\run_backend.bat
```
- API Endpoint: `http://127.0.0.1:8000`
- Interactive Swagger Documentation: `http://127.0.0.1:8000/docs`

### 3. Start the Frontend App
In a new terminal window:
```powershell
.\run_frontend.bat
```
- Web Application: Press `w` to open in browser (`http://localhost:8081`)
- Android / iOS: Scan the terminal QR code with the Expo Go app.

---

## 🧪 Automated Health Verification Suite

EduAI Ethiopia includes a strict automated QA suite:

| # | Check Name | Command | Purpose |
|---|------------|---------|---------|
| 1 | **Backend Compilation** | `python -m compileall` | Validates syntax across all 11 backend directories. |
| 2 | **Import Integrity** | `_all_import_check.py` | Confirms all 59 backend modules import cleanly. |
| 3 | **Pytest Suite** | `pytest tests/` | Runs 70 tests across actors, API routes, migrations. |
| 4 | **Endpoints Smoke Check** | `verify_app.py` | Asserts `/`, `/health`, `/docs`, `/api/v1/constants`. |
| 5 | **TypeScript Typecheck** | `npx tsc --noEmit` | Strict type validation with 0 errors across frontend. |
| 6 | **Expo Configuration** | `npx expo config` | Validates app.json and mobile build configurations. |
| 7 | **ESLint Quality Check** | `npm run lint` | Enforces code cleanliness with 0 errors and 0 warnings. |

---

## 📄 License & Attribution
Developed for the Ethiopian educational community. Empowering the next generation of Ethiopian thinkers, scientists, and leaders.
