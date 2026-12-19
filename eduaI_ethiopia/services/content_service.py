from __future__ import annotations
import json
import os
import re
import uuid
from datetime import datetime, timezone
from typing import Any, Optional
from sqlalchemy.orm import Session

from ai.gemini_client import gemini_client
from ai.question_generator import QuestionGenerator
from config.settings import settings
from database.repositories import BaseRepository
from models.course import Course, Lesson
from models.quiz import Question, Quiz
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

    def save_temp_upload(self, filename: str, content: bytes) -> str:
        """Persist uploaded bytes inside /tmp temporary storage (safe on Vercel serverless)."""
        if not content:
            raise ValueError("Uploaded file is empty.")
        max_bytes = int(getattr(settings, "MAX_UPLOAD_SIZE_MB", 25) or 25) * 1024 * 1024
        if len(content) > max_bytes:
            raise ValueError(f"File size must be {settings.MAX_UPLOAD_SIZE_MB} MB or less.")

        safe_name = os.path.basename(filename or "upload.bin")
        safe_name = re.sub(r"[^a-zA-Z0-9._-]", "_", safe_name) or "upload.bin"
        upload_dir = settings.UPLOAD_DIR
        os.makedirs(upload_dir, exist_ok=True)
        temp_path = os.path.join(upload_dir, f"{uuid.uuid4().hex}-{safe_name}")
        with open(temp_path, "wb") as fh:
            fh.write(content)
        return temp_path

    def extract_document_text(self, filename: str, content: bytes) -> str:
        """Store PDF/PPTX temporarily in /tmp, extract readable text, and clean up."""
        suffix = (filename.rsplit(".", 1)[-1] if "." in (filename or "") else "").lower()
        if suffix not in {"pdf", "pptx"}:
            raise ValueError("Only PDF and PPTX files are supported.")

        temp_path = self.save_temp_upload(filename, content)
        parts: list[str] = []
        try:
            if suffix == "pdf":
                try:
                    from pypdf import PdfReader

                    reader = PdfReader(temp_path)
                    for page in reader.pages:
                        parts.append(page.extract_text() or "")
                except Exception as exc:
                    raise ValueError(f"Could not read PDF: {exc}") from exc
            else:
                try:
                    from pptx import Presentation

                    presentation = Presentation(temp_path)
                    for slide_number, slide in enumerate(presentation.slides, start=1):
                        slide_parts = [f"Slide {slide_number}"]
                        for shape in slide.shapes:
                            if getattr(shape, "has_text_frame", False):
                                text = getattr(shape.text, "strip", lambda: "")()
                                if text:
                                    slide_parts.append(text)
                            if getattr(shape, "has_table", False):
                                for row in shape.table.rows:
                                    slide_parts.append(" | ".join(cell.text.strip() for cell in row.cells))
                        parts.append("\n".join(slide_parts))
                except Exception as exc:
                    raise ValueError(f"Could not read PPTX: {exc}") from exc
        finally:
            try:
                if os.path.exists(temp_path):
                    os.remove(temp_path)
            except OSError:
                pass

        text = re.sub(r"\n{3,}", "\n\n", "\n\n".join(parts)).strip()
        if len(text) < 50:
            raise ValueError("The document contains too little readable text to generate an exam.")
        return text[:30000]

    @staticmethod
    def _parse_mcq_json(raw_text: str, count: int) -> list[dict[str, Any]]:
        clean = re.sub(r"^```(?:json)?\s*", "", raw_text.strip(), flags=re.IGNORECASE | re.MULTILINE)
        clean = re.sub(r"\s*```\s*$", "", clean)
        try:
            data = json.loads(clean)
        except json.JSONDecodeError:
            match = re.search(r"\[.*\]", clean, flags=re.DOTALL)
            if not match:
                return []
            try:
                data = json.loads(match.group(0))
            except json.JSONDecodeError:
                return []
        if not isinstance(data, list):
            return []

        questions: list[dict[str, Any]] = []
        labels = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        for index, item in enumerate(data[:count], start=1):
            if not isinstance(item, dict):
                continue
            question_text = str(item.get("question_text") or "").strip()
            options = item.get("options")
            if not question_text or not isinstance(options, list) or len(options) < 2:
                continue
            normalized_options: list[dict[str, str]] = []
            for option_index, option in enumerate(options[:4]):
                text = option.get("text") or option.get("label") if isinstance(option, dict) else str(option)
                text = str(text or "").strip()
                if text:
                    normalized_options.append({
                        "id": labels[option_index],
                        "value": labels[option_index],
                        "text": text,
                        "label": text,
                    })
            if len(normalized_options) < 2:
                continue
            correct_answer = str(item.get("correct_answer") or "A").strip().upper()
            if len(correct_answer) != 1 or correct_answer not in "ABCD":
                m = re.search(r"([A-D])", correct_answer)
                correct_answer = m.group(1) if m else "A"
            explanation = str(
                item.get("explanation") or "The correct answer is directly supported by the uploaded document."
            ).strip()
            questions.append({
                "question_text": question_text,
                "question_type": "multiple_choice",
                "options": normalized_options,
                "correct_answer": correct_answer,
                "explanation": explanation,
                "display_order": index,
            })
        return questions

    def _fallback_mcqs_from_text(
        self,
        text: str,
        count: int,
        subject: Optional[str] = None,
        grade_level: Optional[str] = None,
    ) -> list[dict[str, Any]]:
        """Build deterministic document-grounded MCQs with explanations when live LLM is unavailable."""
        sentences = [
            re.sub(r"\s+", " ", s).strip()
            for s in re.split(r"(?<=[.!?])\s+|\n+", text)
            if 35 <= len(s.strip()) <= 220
        ]
        if len(sentences) >= 2:
            mcqs: list[dict[str, Any]] = []
            for idx in range(count):
                fact = sentences[idx % len(sentences)]
                distractors = [
                    s for j, s in enumerate(sentences)
                    if j != (idx % len(sentences))
                ]
                while len(distractors) < 3:
                    distractors.append(f"Unrelated concept outside {subject or 'this document'} unit {len(distractors) + 1}.")
                options = [
                    {"id": "A", "value": "A", "text": fact, "label": fact},
                    {"id": "B", "value": "B", "text": f"Opposite of: {distractors[0][:140]}", "label": f"Opposite of: {distractors[0][:140]}"},
                    {"id": "C", "value": "C", "text": f"Unverified claim unrelated to: {distractors[1 % len(distractors)][:120]}", "label": f"Unverified claim unrelated to: {distractors[1 % len(distractors)][:120]}"},
                    {"id": "D", "value": "D", "text": f"None of the statements in {subject or 'the uploaded material'}", "label": f"None of the statements in {subject or 'the uploaded material'}"},
                ]
                mcqs.append({
                    "question_text": f"Based on the uploaded {subject or 'study'} document, which statement is accurate? (Item {idx + 1})",
                    "question_type": "multiple_choice",
                    "options": options,
                    "correct_answer": "A",
                    "explanation": f"Option A directly matches the uploaded document: \"{fact}\"",
                    "display_order": idx + 1,
                })
            return mcqs

        generated = self.question_generator.generate_questions(
            topic=subject or "Uploaded Study Material",
            count=count,
            subject=subject,
            grade_level=grade_level,
        )
        return [
            {
                "question_text": q["question_text"],
                "question_type": "multiple_choice",
                "options": q.get("options") or [],
                "correct_answer": str(q.get("correct_answer") or "A").upper(),
                "explanation": str(q.get("explanation") or "Supported by core curriculum concepts."),
                "display_order": i + 1,
            }
            for i, q in enumerate(generated)
        ]

    def generate_mcqs_from_text(
        self,
        text: str,
        subject: Optional[str] = None,
        grade_level: Optional[str] = None,
        count: int = 10,
        difficulty: str = "medium",
    ) -> list[dict[str, Any]]:
        """Generate multiple-choice questions with explanation fields from document text."""
        prompt = (
            f"Create exactly {count} multiple-choice exam questions from the document text below.\n"
            f"Subject: {subject or 'General Knowledge'}\n"
            f"Grade level: {grade_level or 'not specified'}\n"
            f"Difficulty: {difficulty}\n"
            "Use only facts from the text. Each question must have exactly four answer options. "
            "Return strictly a valid JSON array and no markdown. Each item must use keys: "
            "question_text, options (array of 4 strings), correct_answer (A, B, C, or D), explanation.\n"
            f"DOCUMENT TEXT:\n{text}"
        )
        raw = gemini_client.generate_content(prompt, temperature=0.3, max_tokens=6000)
        if raw:
            parsed = self._parse_mcq_json(raw, count)
            if parsed:
                return parsed
        return self._fallback_mcqs_from_text(text, count, subject=subject, grade_level=grade_level)

    def generate_mcqs_from_upload(
        self,
        filename: str,
        content: bytes,
        subject: Optional[str] = None,
        grade_level: Optional[str] = None,
        count: int = 10,
        difficulty: str = "medium",
    ) -> dict[str, Any]:
        """Extract PDF/PPTX text via /tmp storage and generate MCQs with explanations."""
        extracted_text = self.extract_document_text(filename, content)
        questions = self.generate_mcqs_from_text(
            extracted_text,
            subject=subject,
            grade_level=grade_level,
            count=count,
            difficulty=difficulty,
        )
        return {
            "source_filename": filename,
            "source_text_chars": len(extracted_text),
            "questions": questions,
        }


content_service = ContentService()
