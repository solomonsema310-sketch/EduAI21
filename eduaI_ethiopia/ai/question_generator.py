from __future__ import annotations
import re
import uuid
import secrets
import random
from datetime import datetime, timezone
from typing import Optional, Any


class QuestionGenerator:
    def __init__(self, language: str = "en", curriculum: str = "Ethiopian National Curriculum") -> None:
        self.language: str = language
        self.curriculum: str = curriculum
        self.model_name: str = "eduai-qgen-v1"
        self._question_templates: dict[str, list[dict]] = self._build_templates()
        self.templates: dict[str, list[dict]] = self._question_templates
        self._seed_question_bank: list[dict] = []
        self.difficulty_weights: dict[str, int] = {"easy": 1, "medium": 2, "hard": 3}
        self.grade_level_ranges: dict[str, tuple[int, int]] = {
            "primary": (1, 6),
            "junior_secondary": (7, 8),
            "secondary": (9, 12),
            "higher_education": (13, 16),
        }

    def _build_templates(self) -> dict[str, list[dict]]:
        return {
            "multiple_choice": [
                {
                    "stem_template": "Which of the following best describes {topic}?",
                    "distractor_style": "common_misconceptions",
                    "bloom_level": "remembering",
                },
                {
                    "stem_template": "What is the primary purpose of {topic}?",
                    "distractor_style": "related_but_incorrect",
                    "bloom_level": "understanding",
                },
                {
                    "stem_template": "In the context of {topic}, which statement is true?",
                    "distractor_style": "plausible_falsehoods",
                    "bloom_level": "analyzing",
                },
            ],
            "true_false": [
                {
                    "stem_template": "True or False: {topic} is a fundamental concept that every student should understand.",
                    "bloom_level": "remembering",
                },
            ],
            "short_answer": [
                {
                    "stem_template": "Define {topic} and provide one real-world example.",
                    "bloom_level": "understanding",
                    "expected_keywords": 3,
                },
            ],
            "essay": [
                {
                    "stem_template": "Write a comprehensive essay on {topic}, including its historical development, key principles, and applications in modern Ethiopia.",
                    "bloom_level": "creating",
                    "expected_min_words": 250,
                },
            ],
            "fill_in_the_blank": [
                {
                    "stem_template": "The process of {topic} involves _______ as its most critical step.",
                    "bloom_level": "remembering",
                },
            ],
            "matching": [
                {
                    "stem_template": "Match each concept of {topic} with its correct definition.",
                    "num_pairs": 5,
                    "bloom_level": "understanding",
                },
            ],
            "ordering": [
                {
                    "stem_template": "Arrange the following steps of {topic} in the correct chronological order.",
                    "num_items": 5,
                    "bloom_level": "analyzing",
                },
            ],
        }

    def _bloom_levels(self) -> list[str]:
        return [
            "remembering", "understanding", "applying", "analyzing", "evaluating", "creating",
        ]

    def _pick_template(self, q_type: str) -> dict:
        templates = self._question_templates.get(q_type) or self._question_templates.get("multiple_choice", [])
        if not templates:
            return {}
        return dict(random.choice(templates))

    def _generate_single_question(
        self,
        topic: str,
        question_type: str,
        difficulty: str,
        subject: str,
        grade_level: Optional[str] = None,
        idx: int = 0,
    ) -> dict:
        bloom_levels = self._bloom_levels()
        bloom = bloom_levels[min(idx % len(bloom_levels), len(bloom_levels) - 1)]
        stem_templates = {
            "multiple_choice": [
                f"Which of the following statements about {topic} is accurate?",
                f"What is the most important principle of {topic} in {subject}?",
                f"In Ethiopian {subject} education, {topic} is primarily used for which purpose?",
                f"Which option correctly identifies {topic}?",
            ],
            "true_false": [
                f"True or False: {topic} is always required in {subject}.",
                f"True or False: Understanding {topic} helps students improve their {subject} scores.",
                f"True or False: {topic} was introduced recently in the Ethiopian curriculum.",
            ],
            "short_answer": [
                f"Briefly explain what {topic} means in {subject}.",
                f"List two key characteristics of {topic}.",
                f"How would you apply {topic} in a real-life situation relevant to Ethiopia?",
            ],
            "essay": [
                f"Discuss the significance of {topic} in the {subject} curriculum for Ethiopian students.",
                f"Explain the role of {topic} in solving real-world problems. Use examples from Ethiopian context where applicable.",
                f"Critically evaluate how {topic} contributes to student learning outcomes in {grade_level or 'Grade 10'}.",
            ],
            "fill_in_the_blank": [
                f"{topic} is defined as _______ in standard {subject} textbooks.",
                f"Students in Ethiopia typically first learn about {topic} in Grade _______.",
            ],
        }
        stems = stem_templates.get(question_type) or stem_templates["multiple_choice"]
        stem = stems[idx % len(stems)]
        correct_answer_text = f"The correct explanation for {topic} in {subject}."
        options = None
        if question_type == "multiple_choice":
            correct_option = f"Correct answer about {topic}"
            options = [correct_option]
            for di in range(3):
                options.append(f"Common misconception about {topic} (option {di + 2})")
            random.shuffle(options)
            correct_answer = correct_option
            correct_answer_idx = options.index(correct_option)
        elif question_type == "true_false":
            correct_answer = (idx % 2 == 0)
        elif question_type == "essay":
            correct_answer = correct_answer_text
        else:
            correct_answer = correct_answer_text

        qid = str(uuid.uuid4())
        question: dict[str, Any] = {
            "id": qid,
            "question_id": qid,
            "question_type": question_type,
            "type": question_type,
            "question_text": stem,
            "text": stem,
            "topic": topic,
            "subject": subject,
            "difficulty": difficulty,
            "grade_level": grade_level,
            "bloom_taxonomy_level": bloom,
            "bloom_taxonomy": bloom,
            "curriculum": self.curriculum,
            "language": self.language,
            "marks": 1.0 if question_type in ("multiple_choice", "true_false", "fill_in_the_blank") else (
                5.0 if question_type == "short_answer" else 20.0
            ),
            "options": options,
            "correct_answer": correct_answer,
            "answer": correct_answer,
            "acceptable_answers": [correct_answer] if not isinstance(correct_answer, list) else list(correct_answer),
            "explanation": f"Explanation: {topic} is an important concept within {subject}. Reviewing Chapter on {topic} will reinforce this material.",
            "hints": [
                f"Recall what you learned about {topic} in {subject} class.",
                f"Think about examples of {topic} in everyday Ethiopian life.",
            ],
            "created_at": datetime.now(timezone.utc).isoformat(),
            "source": "ai_generated",
            "model": self.model_name,
        }
        if question_type == "multiple_choice" and isinstance(options, list):
            question["correct_option_index"] = correct_answer_idx
        return question

    def generate_questions(
        self,
        topic: Optional[str] = None,
        count: int = 10,
        question_type: str = "multiple_choice",
        q_type: Optional[str] = None,
        difficulty: str = "medium",
        subject: Optional[str] = None,
        grade_level: Optional[str] = None,
        include_answers: bool = True,
        options_per_mcq: int = 4,
        **kwargs: Any,
    ) -> list[dict]:
        actual_q_type = (q_type if q_type is not None else question_type or "multiple_choice").lower()
        actual_topic = topic or subject or "General Knowledge"
        actual_subject = subject or actual_topic
        count = max(1, int(count or 1))
        questions: list[dict] = []
        for i in range(count):
            q = self._generate_single_question(
                topic=actual_topic,
                question_type=actual_q_type,
                difficulty=difficulty,
                subject=actual_subject,
                grade_level=grade_level,
                idx=i,
            )
            questions.append(q)
            self._seed_question_bank.append(q)
        return questions

    def generate_quiz(
        self,
        topic: Optional[str] = None,
        title: Optional[str] = None,
        total_questions: int = 10,
        num_questions: Optional[int] = None,
        difficulty: str = "medium",
        subject: Optional[str] = None,
        grade_level: Optional[str] = None,
        time_limit_minutes: Optional[int] = None,
        passing_score_percent: float = 50.0,
        shuffle_questions: bool = True,
        include_answers: bool = False,
        question_types: Optional[list[str]] = None,
        description: Optional[str] = None,
        instructions: Optional[str] = None,
        **kwargs: Any,
    ) -> dict:
        actual_count = num_questions if num_questions is not None else total_questions
        actual_count = max(1, int(actual_count or 10))
        actual_topic = topic or subject or "General Knowledge"
        actual_subject = subject or actual_topic
        quiz_id = str(uuid.uuid4())
        qtypes = question_types or ["multiple_choice", "true_false", "short_answer", "essay"]
        qtype_weights = [0.5, 0.2, 0.2, 0.1] if len(qtypes) >= 4 else None
        questions: list[dict] = []
        for i in range(actual_count):
            if qtype_weights and len(qtypes) == len(qtype_weights):
                r = random.random()
                cumulative = 0.0
                picked_type = qtypes[0]
                for t, w in zip(qtypes, qtype_weights):
                    cumulative += w
                    if r <= cumulative:
                        picked_type = t
                        break
            else:
                picked_type = qtypes[i % len(qtypes)] if qtypes else "multiple_choice"
            q = self._generate_single_question(
                topic=actual_topic,
                question_type=picked_type,
                difficulty=difficulty,
                subject=actual_subject,
                grade_level=grade_level,
                idx=i,
            )
            questions.append(q)
        if shuffle_questions:
            random.shuffle(questions)
        total_marks = sum(float(q.get("marks") or 1.0) for q in questions)
        quiz_title = title or f"{actual_subject} Quiz on {actual_topic}"
        return {
            "quiz_id": quiz_id,
            "id": quiz_id,
            "title": quiz_title,
            "slug": quiz_title.lower().replace(" ", "-") + "-" + secrets.token_hex(3),
            "description": description or f"A comprehensive {actual_subject} quiz covering {actual_topic}.",
            "instructions": instructions or (
                "Read each question carefully. Budget your time wisely. Mark only one answer per multiple-choice question unless instructed otherwise."
            ),
            "subject": actual_subject,
            "topic": actual_topic,
            "grade_level": grade_level,
            "difficulty": difficulty,
            "total_questions": len(questions),
            "questions_count": len(questions),
            "questions": questions,
            "question_ids": [q.get("id") for q in questions],
            "total_marks": round(total_marks, 2),
            "passing_score_percent": float(passing_score_percent),
            "time_limit_minutes": time_limit_minutes or (actual_count * 2),
            "shuffle_questions": shuffle_questions,
            "language": self.language,
            "curriculum": self.curriculum,
            "model": self.model_name,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "quiz_info": {
                "title": quiz_title,
                "subject": actual_subject,
                "grade_level": grade_level,
                "topic": actual_topic,
                "difficulty": difficulty,
                "total_questions": len(questions),
                "total_marks": round(total_marks, 2),
                "time_limit_minutes": time_limit_minutes or (actual_count * 2),
                "passing_score_percent": float(passing_score_percent),
                "generated_at": datetime.now(timezone.utc).isoformat(),
                "curriculum": self.curriculum,
                "description": description or "",
                "instructions": instructions or "",
            },
        }

    def add_to_question_bank(self, question: dict) -> str:
        qid = question.get("id") or str(uuid.uuid4())
        q = dict(question)
        q["id"] = qid
        self._seed_question_bank.append(q)
        return qid

    def get_question_bank(self) -> list[dict]:
        return list(self._seed_question_bank)

    def validate_question(self, question: dict) -> dict:
        issues: list[str] = []
        qtext = question.get("question_text") or question.get("text")
        if not qtext:
            issues.append("Missing question text.")
        qtype = question.get("question_type") or question.get("type")
        if qtype not in self._question_templates:
            issues.append(f"Unknown question type: {qtype}")
        if qtype == "multiple_choice":
            opts = question.get("options") or []
            if len(opts) < 2:
                issues.append("Multiple-choice questions require at least 2 options.")
        return {
            "is_valid": len(issues) == 0,
            "issues": issues,
            "question_id": question.get("id"),
            "validated_at": datetime.now(timezone.utc).isoformat(),
        }

    def regenerate_answers(self, question: dict) -> dict:
        return dict(question)


question_generator = QuestionGenerator()


__all__ = ["QuestionGenerator", "question_generator"]
