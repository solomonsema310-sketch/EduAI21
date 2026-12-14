# 📚 EduAI Ethiopia — Comprehensive User & Operator Guide

Welcome to **EduAI Ethiopia**, the unified digital education platform tailored for students, teachers, parents, and educational administrators in Ethiopia.

---

## 🎯 Target Audiences & Roles

| Role | Primary Activities | Key Capabilities |
|------|-------------------|------------------|
| **Student** | Learning, practicing, asking AI, viewing credentials | Enrolls in Grade 8–12 courses, completes interactive lessons, takes model exams, tracks mastery, chats with the Gemini AI learning buddy, displays verified student QR pass. |
| **Teacher** | Curriculum delivery, assessment management | Creates courses and lessons, generates AI questions, grades quizzes, monitors class progress, issues student recommendations. |
| **Parent** | Monitoring academic journey | Views child's course progress, checks exam grades and subject mastery, tracks attendance records. |
| **School Admin** | School management & oversight | Manages teacher and student rosters, coordinates term schedules, generates school performance reports. |
| **System Admin** | Platform maintenance & security | Manages user accounts, enforces RBAC permissions, configures AI endpoints, audits platform logs. |

---

## 📖 Student Journey Walkthrough

### 1. Account Setup & Authentication
1. **Registration**: Launch the mobile or web app and register with your email or username, full name, and your grade level (e.g. *Grade 10* or *Grade 12 Natural Science*).
2. **Sign In**: Enter your credentials to receive an encrypted JWT access and refresh token pair stored safely in SecureStore.

### 2. Dashboard (`/`)
- View your **Momentum Gauge** showing overall curriculum completion.
- See quick stats: Courses Enrolled, Completed, In Progress.
- Access the **AI Subject Quick Launch** to immediately ask questions regarding Mathematics, Physics, Chemistry, Biology, Amharic, or English.
- Review recent courses and resume your latest lessons in one tap.

### 3. Exploring Courses (`/courses`)
- Filter by grade level (*Grade 8* through *Grade 12*) or search by keyword.
- Tap **Enroll in Course** for instant curriculum access.
- Expand a course to see all syllabus chapters.
- Tap **✦ Explain with AI** on any lesson to receive a step-by-step breakdown tailored to your grade level.

### 4. Taking National Model Exams (`/exams`)
- Select your grade level or practice stream:
  - **Grade 8**: Regional Ministry Model Examination.
  - **Grade 10**: Ethiopian General Secondary Education Certificate Examination (EGSECE).
  - **Grade 12 Natural Science**: Ethiopian University Entrance Exam (EUEE).
  - **Grade 12 Social Science**: EUEE Model Exam.
- Start an attempt and answer multiple-choice questions or short essays.
- Submit the exam to receive instant automated scoring, question-by-question review, and explanations.

### 5. Results & Subject Mastery (`/results`)
- View letter grades (`A+`, `A`, `B`, `C`, `Needs Review`) on every attempt.
- Inspect your **National Exam Benchmark** gauge to see how ready you are for official national exams.
- View your **Subject Mastery Breakdown** across Mathematics, Natural Sciences, Social Sciences, and Languages.

### 6. Personal AI Tutor (`/tutor`)
- Select your target subject and grade level.
- Ask questions in English, Amharic, or bilingual queries.
- Receive culturally and contextually rich answers featuring Ethiopian examples (GERD, Great Rift Valley, Ras Dashen, Adwa history).
- Tap suggested follow-up chips to dive deeper into any topic.

### 7. Digital Student ID Pass (`/explore`)
- View your official digital student credential with national emblem 🇪🇹.
- Generates an offline-verifiable QR code encoding your student ID, school name, and academic year.
- Ready for offline attendance scanning and examination hall entrance verification.

---

## 🛠️ Offline Support & Low-Connectivity Design

EduAI Ethiopia is engineered specifically for Ethiopian schools where internet connectivity may be intermittent:
- **Offline Fallback AI**: When internet or API quota is unavailable, the backend automatically switches to its local curriculum knowledge engine.
- **Client Cache**: The mobile application retains your last loaded lessons, quiz attempts, and student ID token locally.
- **Lightweight Payloads**: All API responses are compressed and structured for minimal data bandwidth consumption on 3G and 4G networks.
