from __future__ import annotations
from typing import Optional, Any
from datetime import datetime, timezone
from sqlalchemy.orm import Session

from database.repositories import BaseRepository
from models.course import Course, Lesson
from models.quiz import Quiz, Question
from ai.question_generator import QuestionGenerator
from utils.helpers import generate_slug


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


class ContentService:
    def __init__(self):
        self.course_repo = BaseRepository(Course)
        self.lesson_repo = BaseRepository(Lesson)
        self.quiz_repo = BaseRepository(Quiz)
        self.question_repo = BaseRepository(Question)
        self.question_generator = QuestionGenerator()

    def generate_questions_for_lesson(
        self,
        db: Session,
        lesson_id: int,
        count: int = 5,
        difficulty: str = "medium",
        question_type: str = "multiple_choice",
    ) -> list[dict[str, Any]]:
        lesson = self.lesson_repo.get_by_id(db, lesson_id)
        topic = getattr(lesson, "title", "General Knowledge")
        subject = None
        grade_level = None
        if lesson:
            course = self.course_repo.get_by_id(db, int(getattr(lesson, "course_id", 0) or 0))
            if course:
                subject = getattr(course, "subject", None)
                grade_level = getattr(course, "grade_level", None)
        return self.question_generator.generate_questions(
            topic=topic,
            count=count,
            difficulty=difficulty,
            question_type=question_type,
            subject=subject,
            grade_level=grade_level,
        )

    def generate_quiz_for_course(
        self,
        db: Session,
        course_id: int,
        title: Optional[str] = None,
        num_questions: int = 10,
        difficulty: str = "medium",
    ) -> dict[str, Any]:
        course = self.course_repo.get_by_id(db, course_id)
        if not course:
            raise ValueError(f"Course {course_id} not found")
        course_title = getattr(course, "title", "Course")
        quiz_title = title or f"{course_title} - Assessment Quiz"
        subject = getattr(course, "subject", None)
        grade_level = getattr(course, "grade_level", None)
        topic = getattr(course, "category", None) or getattr(course, "subject", "General")
        return self.question_generator.generate_quiz(
            topic=topic,
            title=quiz_title,
            num_questions=num_questions,
            total_questions=num_questions,
            difficulty=difficulty,
            subject=subject,
            grade_level=grade_level,
        )

    def suggest_improvements(
        self,
        db: Session,
        content_id: int,
        content_type: str = "lesson",
    ) -> dict[str, Any]:
        suggestions = {
            "lesson": [
                "Add visual aids like diagrams and charts",
                "Include real-world examples relevant to Ethiopia",
                "Break long content into smaller sections",
                "Add interactive elements (quizzes, polls)",
                "Include Amharic translations for key terms",
            ],
            "course": [
                "Add introductory video for the course",
                "Include downloadable PDF notes for each lesson",
                "Add discussion forum for student questions",
                "Include practical assignments and projects",
                "Add progress milestones with certificates",
            ],
            "quiz": [
                "Increase variety of question types",
                "Add hints for difficult questions",
                "Include explanations for correct answers",
                "Add time limits for time management practice",
                "Include scenario-based questions",
            ],
        }
        return {
            "content_id": content_id,
            "content_type": content_type,
            "suggestions": suggestions.get(content_type, suggestions["lesson"]),
            "readability_score": 75.0,
            "engagement_score": 68.5,
            "completeness_percent": 82.0,
            "quality_rating": "good",
            "generated_at": _utcnow().isoformat(),
        }

    def translate_content(
        self,
        content: str,
        target_language: str = "am",
        source_language: str = "en",
    ) -> dict[str, Any]:
        mapping = {
            "hello": "ሰላም",
            "goodbye": "ቻው",
            "thank you": "አመሰግናለሁ",
            "yes": "አዎ",
            "no": "አይደለም",
            "student": "ተማሪ",
            "teacher": "ምህርት",
            "school": "ትምህርት ቤት",
            "education": "ትምህርት",
            "learn": "ይማሩ",
            "mathematics": "ሂሳብ",
            "english": "እንግሊዝኛ",
            "biology": "ባዮሎጂ",
            "physics": "ፊዚክስ",
            "chemistry": "ኬሚስትሪ",
            "history": "ታሪክ",
            "geography": "ጂኦግራፊ",
        }
        translated_parts = []
        text_lower = content.lower()
        for word in str(content).split():
            wl = word.lower().strip(".,!?;:")
            if wl in mapping:
                translated_parts.append(mapping[wl])
            else:
                translated_parts.append(word)
        translated_text = " ".join(translated_parts) if translated_parts else content
        return {
            "original": content,
            "translated": translated_text,
            "source_language": source_language,
            "target_language": target_language,
            "confidence_score": 0.65 if target_language == "am" else 0.7,
            "translation_method": "hybrid_rule_based",
        }

    def generate_lesson_outline(
        self,
        topic: str,
        subject: Optional[str] = None,
        grade_level: Optional[str] = None,
        duration_minutes: int = 45,
    ) -> dict[str, Any]:
        sections = min(6, max(3, duration_minutes // 10))
        outline_sections = []
        templates = [
            ("Introduction", "Introduce the topic and learning objectives"),
            ("Key Concepts", "Explain the core principles and definitions"),
            ("Examples", "Work through practical examples step-by-step"),
            ("Activity", "Interactive exercise or group discussion"),
            ("Practice", "Guided practice problems with hints"),
            ("Summary", "Review key points and preview next lesson"),
        ]
        for i in range(sections):
            title, desc = templates[i % len(templates)]
            outline_sections.append({
                "section_number": i + 1,
                "title": title,
                "duration_minutes": duration_minutes // sections,
                "description": f"{desc} for {topic}",
                "learning_objectives": [
                    f"Understand {topic} concepts",
                    f"Apply {topic} to solve problems",
                ],
                "resources": [
                    "Whiteboard and markers",
                    "Student notebooks",
                    f"Reference materials on {topic}",
                ],
            })
        return {
            "topic": topic,
            "subject": subject,
            "grade_level": grade_level,
            "total_duration_minutes": duration_minutes,
            "sections": outline_sections,
            "prerequisites": [f"Basic knowledge of {topic or subject}"] if topic else [],
            "assessment_methods": [
                "Formative quiz at end of lesson",
                "Class participation",
                "Homework assignment",
            ],
            "differentiation_strategies": [
                "Advanced: Extension problems",
                "Support: Peer tutoring and guided notes",
                "ELL: Visual aids and vocabulary list",
            ],
        }

    def bulk_create_lessons(
        self,
        db: Session,
        course_id: int,
        lessons_data: list[dict[str, Any]],
        created_by: Optional[int] = None,
    ) -> list[Lesson]:
        course = self.course_repo.get_by_id(db, course_id)
        if not course:
            raise ValueError(f"Course {course_id} not found")
        created = []
        for idx, ld in enumerate(lessons_data, start=1):
            title = ld.get("title") or f"Lesson {idx}"
            order = ld.get("lesson_order") or idx
            slug = generate_slug(f"{title}-{course_id}-{idx}")
            lesson = Lesson(
                course_id=course_id,
                title=title,
                slug=slug,
                description=ld.get("description"),
                content=ld.get("content"),
                lesson_order=order,
                section=ld.get("section"),
                video_url=ld.get("video_url"),
                audio_url=ld.get("audio_url"),
                document_url=ld.get("document_url"),
                external_url=ld.get("external_url"),
                is_published=ld.get("is_published", False),
                is_free_preview=ld.get("is_free_preview", False),
                learning_objectives=ld.get("learning_objectives") or [],
                attachments=ld.get("attachments") or [],
                created_at=_utcnow(),
                updated_at=_utcnow(),
            )
            db.add(lesson)
            created.append(lesson)
        course.total_lessons = (course.total_lessons or 0) + len(created)
        course.updated_at = _utcnow()
        db.add(course)
        db.commit()
        for l in created:
            db.refresh(l)
        return created

    def get_content_stats(
        self, db: Session, creator_id: Optional[int] = None,
    ) -> dict[str, Any]:
        courses = self.course_repo.get_all(db)
        lessons = self.lesson_repo.get_all(db)
        quizzes = self.quiz_repo.get_all(db)
        questions = self.question_repo.get_all(db)
        return {
            "total_courses": len(courses),
            "total_lessons": len(lessons),
            "total_quizzes": len(quizzes),
            "total_questions": len(questions),
            "published_courses": sum(1 for c in courses if getattr(c, "is_published", False)),
            "published_lessons": sum(1 for l in lessons if getattr(l, "is_published", False)),
            "published_quizzes": sum(1 for q in quizzes if getattr(q, "is_published", False)),
            "draft_courses": sum(1 for c in courses if not getattr(c, "is_published", True)),
            "average_questions_per_quiz": (
                len(questions) / len(quizzes) if quizzes else 0.0
            ),
            "average_lessons_per_course": (
                len(lessons) / len(courses) if courses else 0.0
            ),
        }

    def validate_content(
        self, content_type: str, content_data: dict[str, Any],
    ) -> dict[str, Any]:
        issues: list[str] = []
        warnings: list[str] = []
        required_fields = {
            "course": ["title", "teacher_id"],
            "lesson": ["title", "course_id"],
            "quiz": ["title"],
            "question": ["question_type", "question_text"],
        }
        required = required_fields.get(content_type, [])
        for field in required:
            if field not in content_data or content_data[field] in (None, ""):
                issues.append(f"Missing required field: {field}")
        title = content_data.get("title") or content_data.get("question_text") or ""
        if len(str(title)) < 3:
            issues.append(f"Title is too short (min 3 characters)")
        elif len(str(title)) < 10:
            warnings.append(f"Title is quite short, consider being more descriptive")
        desc = content_data.get("description") or content_data.get("explanation") or ""
        if desc and len(str(desc)) > 10000:
            warnings.append(f"Description is very long, consider splitting content")
        is_valid = len(issues) == 0
        return {
            "is_valid": is_valid,
            "issues": issues,
            "warnings": warnings,
            "content_type": content_type,
            "quality_score": max(0, 100 - len(issues) * 20 - len(warnings) * 5),
            "recommendations": [
                "Always include learning objectives",
                "Add visuals to improve engagement",
                "Use culturally relevant examples for Ethiopia",
            ] if not issues else [],
        }


content_service = ContentService()
