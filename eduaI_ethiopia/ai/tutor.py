from __future__ import annotations
import re
import uuid
import random
from datetime import datetime, timezone
from typing import Optional, Any


SUBJECT_KEYWORDS = {
    "math": "Mathematics",
    "maths": "Mathematics",
    "algebra": "Mathematics",
    "geometry": "Mathematics",
    "calculus": "Mathematics",
    "biology": "Biology",
    "physics": "Physics",
    "chemistry": "Chemistry",
    "english": "English",
    "amharic": "Amharic",
    "history": "History",
    "geography": "Geography",
    "citizenship": "Citizenship Education",
    "civics": "Citizenship Education",
    "general science": "General Science",
    "social studies": "Social Studies",
    "agriculture": "Agriculture",
    "horticulture": "Agriculture",
    "apiculture": "Agriculture",
    "ict": "Information Technology",
    "information technology": "Information Technology",
    "computer": "Information Technology",
    "programming": "Information Technology",
    "python": "Information Technology",
    "economics": "Economics",
}


class AITutor:
    def __init__(self, model_name: Optional[str] = None, language: str = "en") -> None:
        self.model_name: str = model_name or "eduai-tutor-v1"
        self.language: str = language
        self._conversation_history: dict[int, list] = {}
        self.conversation_history: dict[int, list] = self._conversation_history
        self._system_prompts: dict[str, str] = {
            "default": "You are an expert AI tutor for K-12 and higher education in Ethiopia. Provide clear, step-by-step explanations in {language}. Be encouraging and culturally relevant.",
            "math": "Solve math problems step by step. Use Ethiopian curriculum examples. Show all working clearly.",
            "science": "Explain scientific concepts with real-world examples relevant to Ethiopia's context.",
        }
        self.max_history_per_student: int = 100
        self.knowledge_base_version: str = "v1.0.0"

    def add_to_history(self, student_id: int, role: str, content: str) -> None:
        if student_id not in self._conversation_history:
            self._conversation_history[student_id] = []
        self._conversation_history[student_id].append({
            "role": role,
            "content": content,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })
        if len(self._conversation_history[student_id]) > self.max_history_per_student:
            self._conversation_history[student_id] = self._conversation_history[student_id][-self.max_history_per_student:]

    def get_conversation_history(self, student_id: int) -> list:
        return list(self._conversation_history.get(student_id, []))

    def clear_conversation_history(self, student_id: Optional[int] = None) -> None:
        if student_id is None:
            self._conversation_history.clear()
        elif student_id in self._conversation_history:
            del self._conversation_history[student_id]

    def _detect_subject(self, query: str) -> tuple[str, Optional[str]]:
        text_lower = str(query or "").lower()
        for kw, subject in SUBJECT_KEYWORDS.items():
            if kw in text_lower:
                return subject, kw
        return "General Knowledge", None

    @staticmethod
    def _normalize_subject(subject: Optional[str], detected_subject: str) -> str:
        raw = (subject or "").strip()
        if not raw or raw.lower() in {"general", "general knowledge", "all"}:
            return detected_subject
        alias = {
            "it": "Information Technology",
            "ict": "Information Technology",
            "math": "Mathematics",
            "maths": "Mathematics",
            "civics": "Citizenship Education",
            "citizenship": "Citizenship Education",
            "agri": "Agriculture",
            "science": "General Science",
        }
        return alias.get(raw.lower(), raw)

    def generate_response(
        self,
        student_id: int,
        student_query: Optional[str] = None,
        message: Optional[str] = None,
        subject: Optional[str] = None,
        context: Optional[dict] = None,
        include_sources: bool = False,
        max_tokens: int = 500,
        **kwargs: Any,
    ) -> dict:
        query = message if message is not None else student_query
        query_text = str(query or "").strip()
        detected_subject, matched_kw = self._detect_subject(query_text)
        final_subject = self._normalize_subject(subject, detected_subject)
        grade_level = context.get("grade_level") if isinstance(context, dict) else None
        req_lang = (context.get("language") if isinstance(context, dict) else None) or self.language
        if re.search(r"[\u1200-\u137F]", query_text):
            req_lang = "am"

        prior_history = self.get_conversation_history(student_id)
        if query_text:
            self.add_to_history(student_id, "user", query_text)

        ai_reply = None
        suggestions: list[str] = []
        used_gemini = False
        try:
            from ai.gemini_client import gemini_client
            used_gemini = gemini_client.is_configured
            ai_reply = gemini_client.chat(
                history=prior_history,
                message=query_text,
                subject=final_subject,
                grade_level=grade_level,
                context=context,
            )
            suggestions = gemini_client.suggest_followups(
                query=query_text,
                subject=final_subject,
                grade_level=grade_level,
            )
        except Exception:
            ai_reply = None

        final_response = ai_reply or self._generate_simulated_explanation(
            query_text, final_subject, context=context or {},
        )
        if not suggestions:
            suggestions = [
                f"Give me a worked example in {final_subject}",
                f"Practice {final_subject} exam questions",
                f"Explain {final_subject} with an Ethiopian example",
            ]
        self.add_to_history(student_id, "assistant", final_response)

        result: dict[str, Any] = {
            "response": final_response,
            "message": final_response,
            "student_id": student_id,
            "query": query_text,
            "subject": final_subject,
            "detected_subject": detected_subject,
            "matched_keyword": matched_kw,
            "language": req_lang,
            "model": self.model_name,
            "mode": "gemini" if used_gemini else "curriculum-engine",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "confidence_score": 0.9 if used_gemini else 0.85,
            "next_suggestions": suggestions,
            "difficulty_level": "intermediate",
            "curriculum_standard": "Ethiopian National Curriculum",
            "message_id": str(uuid.uuid4()),
        }
        if include_sources:
            result["sources"] = [
                {"title": f"{final_subject} Textbook ({grade_level or 'Grades 8–12'})", "type": "curriculum"},
                {"title": "Ethiopian Ministry of Education Curriculum Framework", "type": "official"},
            ]
        return result

    def _generate_simulated_explanation(
        self, query: str, subject: str, context: Optional[dict] = None,
    ) -> str:
        q = (query or "").strip()
        if not q:
            return "Please ask me a question. I can help you with math, science, languages, and more subjects in the Ethiopian curriculum!"
        has_question_mark = "?" in q
        lower = q.lower()
        if has_question_mark or lower.startswith(("what", "how", "why", "when", "where", "who", "is", "are", "can", "could", "would", "should", "which")):
            return (
                f"Great question about {subject}! Here is a step-by-step explanation: "
                f"Based on the Ethiopian National Curriculum for this topic, let's break it down into clear parts. "
                f"First, understand the key concepts involved. "
                f"Then apply the standard method taught in Ethiopian schools. "
                f"Finally, verify your answer using checking techniques. "
                f"Would you like me to provide a concrete example with numbers related to daily life in Ethiopia?"
            )
        return (
            f"Let me help you with: '{q}'. "
            f"In {subject}, we approach this systematically. "
            f"The key principle here is understanding the fundamentals before attempting the solution. "
            f"Here is a structured answer: I will explain the concept, then show the method, then give a worked example. "
            f"Please ask follow-up questions if any step is not clear!"
        )

    def grade_answer(
        self,
        question: Optional[dict] = None,
        student_answer: Optional[Any] = None,
        question_text: Optional[str] = None,
        question_type: Optional[str] = None,
        correct_answer: Optional[Any] = None,
        max_marks: Optional[float] = None,
        student_id: Optional[int] = None,
        show_feedback: bool = True,
        **kwargs: Any,
    ) -> dict:
        q_text = question_text
        q_type = question_type
        correct = correct_answer
        mm = max_marks
        if isinstance(question, dict):
            q_text = q_text or question.get("question_text") or question.get("text")
            q_type = q_type or question.get("question_type") or question.get("type")
            correct = correct or question.get("correct_answer") or question.get("answer")
            mm = mm or question.get("marks") or question.get("max_marks") or 1.0

        q_type = (q_type or "multiple_choice").lower()
        max_m = float(mm or 1.0)
        marks_obtained: float = 0.0
        is_correct: bool = False
        is_partial: bool = False
        feedback_parts: list[str] = []

        if q_type in {"true_false", "multiple_choice", "fill_in_the_blank"}:
            correct_str = str(correct).strip().lower() if correct is not None else ""
            student_str = str(student_answer).strip().lower() if student_answer is not None else ""
            if correct_str and student_str == correct_str:
                marks_obtained = max_m
                is_correct = True
                feedback_parts.append("Correct! Well done.")
            elif student_str and correct_str and student_str in correct_str:
                marks_obtained = round(max_m * 0.5, 2)
                is_partial = True
                feedback_parts.append("Partially correct. Review the exact answer.")
            else:
                marks_obtained = 0.0
                feedback_parts.append("Incorrect. Review the correct answer provided.")
        elif q_type == "short_answer":
            correct_words = set(re.findall(r"\w+", str(correct or "").lower()))
            student_words = set(re.findall(r"\w+", str(student_answer or "").lower()))
            if correct_words and student_words:
                overlap = correct_words & student_words
                ratio = len(overlap) / len(correct_words)
            else:
                ratio = 0.0
            if ratio >= 0.85:
                marks_obtained = max_m
                is_correct = True
                feedback_parts.append("Correct! Your answer matches the expected keywords.")
            elif ratio >= 0.5:
                marks_obtained = round(max_m * 0.6, 2)
                is_partial = True
                feedback_parts.append("Partially correct. Include more details for full marks.")
            else:
                marks_obtained = 0.0
                feedback_parts.append("Incorrect. Review the key terms in the correct answer.")
        elif q_type == "essay":
            correct_words = set(re.findall(r"\w+", str(correct or "").lower()))
            student_words = set(re.findall(r"\w+", str(student_answer or "").lower()))
            if correct_words and student_words:
                overlap = correct_words & student_words
                ratio = len(overlap) / len(correct_words)
            else:
                ratio = 0.0
            if ratio >= 0.7:
                marks_obtained = max_m
                is_correct = True
                feedback_parts.append("Excellent! Comprehensive essay covering all key points.")
            elif ratio >= 0.5:
                marks_obtained = round(max_m * ratio, 2)
                is_partial = True
                feedback_parts.append(f"Partial credit (ratio {ratio:.0%}). Include more arguments and evidence.")
            else:
                marks_obtained = 0.0
                feedback_parts.append("Essay needs more development of core ideas and examples.")
        else:
            marks_obtained = 0.0
            feedback_parts.append(f"Unknown question type: {q_type}")

        score = marks_obtained
        result: dict[str, Any] = {
            "is_correct": is_correct,
            "correct": is_correct,
            "is_partially_correct": is_partial,
            "partial": is_partial,
            "marks_obtained": marks_obtained,
            "score": score,
            "marks_allocated": max_m,
            "max_marks": max_m,
            "percentage": round((marks_obtained / max_m) * 100, 2) if max_m > 0 else 0.0,
            "question_type": q_type,
            "question_text": q_text,
            "student_answer": student_answer,
            "correct_answer": correct,
            "graded_at": datetime.now(timezone.utc).isoformat(),
            "grading_method": "rule-based",
        }
        if show_feedback:
            result["feedback"] = " ".join(feedback_parts)
            result["suggestions_for_improvement"] = [
                "Review the textbook chapter for this topic.",
                "Practice 3-5 similar questions with a study partner.",
                "Write a summary of the concept in your own words.",
            ]
        return result

    def give_hint(self, question: dict, student_id: int, hint_level: int = 1) -> dict:
        q_text = question.get("question_text") or question.get("text") or ""
        q_type = question.get("question_type") or question.get("type") or "general"
        subject = question.get("subject") or "General"
        hints_by_level = {
            1: f"Start by identifying what concept of {subject} this question tests.",
            2: f"Recall the standard formula or method taught in {subject} for problems like this.",
            3: f"Try setting up the solution: For '{q_text[:80]}', begin by writing down what is given and what you need to find.",
        }
        hint_text = hints_by_level.get(max(1, min(3, hint_level)), hints_by_level[1])
        return {
            "hint": hint_text,
            "hint_level": max(1, min(3, hint_level)),
            "student_id": student_id,
            "question_type": q_type,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }

    def create_study_plan(self, student_id: int, subjects: list[str], weeks: int = 4, goal: str = "improve") -> dict:
        plan: dict[str, Any] = {
            "student_id": student_id,
            "duration_weeks": weeks,
            "goal": goal,
            "subjects": list(subjects),
            "created_at": datetime.now(timezone.utc).isoformat(),
            "total_study_hours_per_week": 10,
            "daily_sessions": [],
            "weekly_milestones": [],
            "tips": [
                "Study at the same time every day to build a habit.",
                "Take a 10-minute break every 50 minutes.",
                "Review what you learned on the weekend.",
            ],
        }
        for i in range(weeks):
            plan["weekly_milestones"].append({
                "week": i + 1,
                "objective": f"Complete roughly {int(100 * (i + 1) / weeks)}% of syllabus coverage",
                "practice_exam_score_target": min(100, 40 + (i + 1) * 15),
            })
        return plan

    def generate_practice_questions(self, subject: str, count: int = 5, difficulty: str = "medium") -> list[dict]:
        from ai.question_generator import QuestionGenerator
        gen = QuestionGenerator()
        return gen.generate_questions(topic=subject, count=count, difficulty=difficulty)


ai_tutor = AITutor()


__all__ = ["AITutor", "ai_tutor"]
