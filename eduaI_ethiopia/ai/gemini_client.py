# -*- coding: utf-8 -*-
"""
Google Gemini AI Client for EduAI Ethiopia.
Provides native integration with Google's Gemini LLM (gemini-1.5-flash / gemini-2.0-flash / gemini-1.5-pro)
with intelligent curriculum-aware fallback for Ethiopian K-12 education (Grades 8 to 12).
"""

from __future__ import annotations
import json
import logging
import os
import re
from typing import Any, Optional
import httpx

logger = logging.getLogger(__name__)

SYSTEM_PROMPT_ETHIOPIAN_TUTOR = (
    "You are an expert, encouraging AI learning buddy and tutor for the Ethiopian National Curriculum (Grades 8 through 12). "
    "You teach subjects including Mathematics, Physics, Chemistry, Biology, General Science, English, Amharic, "
    "History, Geography, Economics, Citizenship Education, and Information Technology. "
    "Guidelines:\n"
    "1. Give clear, step-by-step explanations suited to the student's grade level.\n"
    "2. Use relatable examples from Ethiopia (e.g., GERD, Rift Valley, Semien Mountains, Adwa heritage, Ethiopian economy).\n"
    "3. Support questions in English, Amharic, or bilingual queries.\n"
    "4. Be friendly, motivating, and encourage critical thinking.\n"
    "5. Keep responses concise, well-formatted with bullet points and bold headers when helpful."
)


class GeminiClient:
    """Client for Google Gemini API with robust offline curriculum engine."""

    def __init__(
        self,
        api_key: Optional[str] = None,
        model: Optional[str] = None,
        base_url: str = "https://generativelanguage.googleapis.com/v1beta",
    ) -> None:
        self.api_key = (
            api_key
            or os.environ.get("GEMINI_API_KEY")
            or os.environ.get("GOOGLE_API_KEY")
            or os.environ.get("GOOGLE_GENAI_API_KEY")
        )
        self.model = model or os.environ.get("GEMINI_MODEL") or "gemini-1.5-flash"
        self.base_url = base_url.rstrip("/")
        self.timeout = 20.0

    @property
    def is_configured(self) -> bool:
        return bool(self.api_key and len(self.api_key.strip()) > 10)

    def generate_content(
        self,
        prompt: str,
        system_instruction: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: int = 1024,
    ) -> Optional[str]:
        """Calls Gemini generateContent endpoint."""
        if not self.is_configured:
            return None

        url = f"{self.base_url}/models/{self.model}:generateContent?key={self.api_key}"
        payload: dict[str, Any] = {
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {
                "temperature": temperature,
                "maxOutputTokens": max_tokens,
            },
        }
        if system_instruction:
            payload["systemInstruction"] = {
                "parts": [{"text": system_instruction}]
            }

        try:
            with httpx.Client(timeout=self.timeout) as client:
                resp = client.post(url, json=payload)
                if resp.status_code == 200:
                    data = resp.json()
                    candidates = data.get("candidates", [])
                    if candidates:
                        parts = candidates[0].get("content", {}).get("parts", [])
                        if parts:
                            return parts[0].get("text", "").strip()
                else:
                    logger.warning(
                        f"Gemini API returned status {resp.status_code}: {resp.text[:200]}"
                    )
        except Exception as e:
            logger.warning(f"Gemini API call failed: {e}")

        return None

    def chat(
        self,
        history: list[dict[str, str]],
        message: str,
        subject: Optional[str] = None,
        grade_level: Optional[str] = None,
        context: Optional[dict] = None,
    ) -> str:
        """Conducts a chat turn with Gemini or smart curriculum fallback."""
        sys_inst = SYSTEM_PROMPT_ETHIOPIAN_TUTOR
        if subject:
            sys_inst += f"\nThe current subject is {subject}."
        if grade_level:
            sys_inst += f" The student is in {grade_level}."
        if context:
            sys_inst += f" Context: {json.dumps(context)}"

        # Attempt live Gemini chat if configured
        if self.is_configured:
            # Build Gemini contents history
            contents = []
            for item in history[-6:]:
                role = "model" if item.get("role") in ("assistant", "model") else "user"
                text = item.get("content", "").strip()
                if text:
                    contents.append({"role": role, "parts": [{"text": text}]})
            if not contents or contents[-1]["parts"][0]["text"] != message:
                contents.append({"role": "user", "parts": [{"text": message}]})

            url = f"{self.base_url}/models/{self.model}:generateContent?key={self.api_key}"
            payload: dict[str, Any] = {
                "contents": contents,
                "systemInstruction": {"parts": [{"text": sys_inst}]},
                "generationConfig": {"temperature": 0.7, "maxOutputTokens": 800},
            }
            try:
                with httpx.Client(timeout=self.timeout) as client:
                    resp = client.post(url, json=payload)
                    if resp.status_code == 200:
                        data = resp.json()
                        candidates = data.get("candidates", [])
                        if candidates:
                            parts = candidates[0].get("content", {}).get("parts", [])
                            if parts:
                                return parts[0].get("text", "").strip()
            except Exception as e:
                logger.warning(f"Gemini chat failed, using fallback: {e}")

        # Intelligent Ethiopian Curriculum Fallback
        language = context.get("language") if isinstance(context, dict) else None
        return self._curriculum_fallback_response(
            message,
            subject,
            grade_level,
            history=history,
            language=language,
        )

    def explain_concept(
        self,
        concept: str,
        subject: Optional[str] = None,
        grade_level: Optional[str] = None,
        language: str = "en",
    ) -> dict[str, Any]:
        """Provides an in-depth pedagogical explanation of a concept."""
        prompt = (
            f"Explain the concept '{concept}' for a {grade_level or 'secondary'} student in {subject or 'their studies'}. "
            f"Format with:\n"
            f"1. Clear definition\n"
            f"2. Core principles / Step-by-step explanation\n"
            f"3. Practical Ethiopian real-life example\n"
            f"4. Key takeaway or formula"
        )
        ai_resp = self.generate_content(prompt, system_instruction=SYSTEM_PROMPT_ETHIOPIAN_TUTOR)
        if ai_resp:
            return {
                "concept": concept,
                "subject": subject,
                "grade_level": grade_level,
                "explanation": ai_resp,
                "source": "gemini",
                "model": self.model,
            }

        # Fallback explanation
        fallback_text = self._curriculum_fallback_response(concept, subject, grade_level)
        return {
            "concept": concept,
            "subject": subject,
            "grade_level": grade_level,
            "explanation": fallback_text,
            "source": "eduai-curriculum-engine",
            "model": "eduai-tutor-v1",
        }

    def generate_quiz_questions(
        self,
        topic: str,
        subject: Optional[str] = None,
        grade_level: Optional[str] = None,
        count: int = 3,
        difficulty: str = "medium",
    ) -> list[dict[str, Any]]:
        """Generates multiple choice questions using Gemini or local curriculum bank."""
        prompt = (
            f"Generate {count} multiple-choice questions for Grade {grade_level or '10'} on the topic '{topic}' in {subject or 'General Science'}. "
            f"Difficulty: {difficulty}. "
            f"Output strictly as a valid JSON array of objects with keys: "
            f"'question_text', 'options' (array of objects with 'id', 'text', 'value', 'label'), 'correct_answer' (one of 'a', 'b', 'c', 'd'), 'explanation'. "
            f"Do not include markdown code fences or backticks."
        )
        ai_resp = self.generate_content(prompt, temperature=0.4)
        if ai_resp:
            try:
                # Strip any accidental markdown formatting
                clean = re.sub(r"^```json\s*", "", ai_resp.strip(), flags=re.MULTILINE)
                clean = re.sub(r"^```\s*", "", clean, flags=re.MULTILINE)
                data = json.loads(clean.strip())
                if isinstance(data, list) and len(data) > 0:
                    formatted = []
                    for idx, q in enumerate(data[:count], start=1):
                        opts = []
                        for opt in q.get("options", []):
                            if isinstance(opt, dict):
                                oid = str(opt.get("id") or opt.get("value") or "a")
                                otxt = str(opt.get("text") or opt.get("label") or "")
                                opts.append({"id": oid, "value": oid, "text": otxt, "label": otxt})
                            else:
                                s = str(opt)
                                opts.append({"id": s, "value": s, "text": s, "label": s})
                        formatted.append({
                            "question_text": q.get("question_text", f"Question on {topic}"),
                            "question_type": "multiple_choice",
                            "difficulty": difficulty,
                            "subject": subject,
                            "grade_level": grade_level,
                            "options": opts,
                            "correct_answer": q.get("correct_answer", "a"),
                            "explanation": q.get("explanation", f"Based on {topic} principles."),
                            "marks": 1.0,
                            "display_order": idx,
                        })
                    return formatted
            except Exception as e:
                logger.warning(f"Could not parse Gemini JSON questions: {e}")

        # Local fallback questions
        return self._generate_fallback_questions(topic, subject, grade_level, count, difficulty)

    @staticmethod
    def _normalize_subject(subject: Optional[str]) -> Optional[str]:
        if not subject:
            return None
        s = subject.strip()
        lower = s.lower()
        aliases = {
            "general": None,
            "general knowledge": None,
            "math": "Mathematics",
            "maths": "Mathematics",
            "it": "Information Technology",
            "ict": "Information Technology",
            "civics": "Citizenship Education",
            "citizenship": "Citizenship Education",
            "agri": "Agriculture",
            "science": "General Science",
        }
        return aliases.get(lower, s)

    def _get_curriculum_catalog(self) -> list[dict[str, Any]]:
        cached = getattr(self, "_cached_catalog", None)
        if cached is not None:
            return cached
        try:
            from curriculum_chapters import get_all_full_curriculum_courses
            cached = get_all_full_curriculum_courses()
        except Exception:
            cached = []
        self._cached_catalog = cached
        return cached

    def _search_curriculum_unit(
        self,
        query: str,
        subject: Optional[str] = None,
        grade_level: Optional[str] = None,
    ) -> Optional[tuple[dict[str, Any], dict[str, Any]]]:
        catalog = self._get_curriculum_catalog()
        if not catalog:
            return None

        norm_subj = self._normalize_subject(subject)
        stop_words = {
            "what", "how", "why", "when", "where", "who", "which", "explain", "tell", "about",
            "give", "show", "step", "steps", "please", "help", "with", "for", "the", "and",
            "from", "that", "this", "into", "more", "detailed", "explanation", "example",
            "examples", "ethiopian", "context", "practice", "questions", "question", "mean",
            "does", "work", "are", "is", "can", "you", "define", "between", "difference",
            "solve", "calculate", "compute", "find", "value", "equation", "formula",
            "problem", "answer", "deeper", "were", "was", "have", "has", "had",
        }
        tokens = [
            tok for tok in re.findall(r"[a-z0-9\u1200-\u137F]+", query.lower())
            if len(tok) >= 3 and tok not in stop_words
        ]
        if not tokens:
            return None

        best_score = 0
        best_match: Optional[tuple[dict[str, Any], dict[str, Any]]] = None

        for course in catalog:
            c_subj = str(course.get("subject") or "")
            c_grade = str(course.get("grade_level") or "")
            subj_bonus = 6 if norm_subj and c_subj.lower() == norm_subj.lower() else 0
            grade_bonus = 4 if grade_level and c_grade.lower() == grade_level.lower() else 0

            for ch in course.get("chapters", []):
                notes = ch.get("structured_notes") or {}
                title_txt = str(ch.get("title") or "").lower()
                defs_txt = " ".join(
                    f"{d.get('term', '')} {d.get('amharic', '')} {d.get('definition', '')}"
                    for d in notes.get("definitions", [])
                ).lower()
                rules_txt = " ".join(
                    f"{r.get('title', '')} {r.get('expression', '')} {r.get('note', '')}"
                    for r in notes.get("formulas_or_rules", [])
                ).lower()
                examples_txt = " ".join(
                    f"{e.get('problem', '')} {e.get('answer', '')}"
                    for e in notes.get("examples", [])
                ).lower()
                body_txt = " ".join([
                    str(notes.get("overview") or ""),
                    " ".join(notes.get("key_concepts") or []),
                    str(notes.get("summary") or ""),
                    examples_txt,
                ]).lower()

                hit_score = 0
                for tok in tokens:
                    if tok in title_txt:
                        hit_score += 4
                    if tok in defs_txt or tok in rules_txt:
                        hit_score += 3
                    elif tok in body_txt:
                        hit_score += 2

                if hit_score == 0:
                    continue

                total_score = hit_score + subj_bonus + grade_bonus
                if total_score > best_score:
                    best_score = total_score
                    best_match = (course, ch)

        min_score = 2 if len(tokens) <= 2 else 3
        return best_match if best_score >= min_score else None

    def _get_previous_topic_query(self, history: Optional[list[dict[str, str]]], current_query: str) -> Optional[str]:
        if not history:
            return None
        meta_phrases = (
            "step-by-step", "step by step", "ethiopian context", "practice", "quiz",
            "example", "summary", "tell me more", "explain more", "another",
        )
        cur_clean = current_query.strip().lower()
        for item in reversed(history):
            if item.get("role") != "user":
                continue
            txt = (item.get("content") or "").strip()
            if not txt or txt.lower() == cur_clean:
                continue
            if any(p in txt.lower() for p in meta_phrases) and len(txt) < 65:
                continue
            return txt
        return None

    def suggest_followups(
        self,
        query: str,
        subject: Optional[str] = None,
        grade_level: Optional[str] = None,
    ) -> list[str]:
        norm_subj = self._normalize_subject(subject)
        match = self._search_curriculum_unit(query, norm_subj, grade_level)
        if match:
            course, ch = match
            unit_num = ch.get("unit_number", 1)
            next_ch = next(
                (c for c in course.get("chapters", []) if c.get("unit_number") == unit_num + 1),
                None,
            )
            short_title = str(ch.get("title") or "").split("(")[0].strip()
            suggestions = [
                f"Show a worked step-by-step example for {short_title}",
                f"Give me a practice question on {short_title}",
            ]
            if next_ch:
                next_short = str(next_ch.get("title") or "").split("(")[0].strip()
                suggestions.append(f"Explain {next_short}")
            else:
                suggestions.append(f"Give an Ethiopian real-life example for {short_title}")
            return suggestions

        subj_label = norm_subj or "Science & Math"
        return [
            f"Give me a worked example in {subj_label}",
            f"Practice {subj_label} exam questions",
            f"Explain {subj_label} with an Ethiopian example",
        ]

    def _format_chapter_tutor_reply(
        self,
        course: dict[str, Any],
        ch: dict[str, Any],
        mode: str = "full",
        query: str = "",
    ) -> str:
        notes = ch.get("structured_notes") or {}
        grade = course.get("grade_level", "")
        subj = course.get("subject", "")
        header = f"**{ch.get('title', 'Curriculum Unit')}** ({grade} {subj})"
        q_tokens = {tok for tok in re.findall(r"[a-z0-9\u1200-\u137F]{3,}", (query or "").lower())}

        def _pick_best(items: list[Any], text_fn) -> Any:
            if not items:
                return None
            if not q_tokens:
                return items[0]
            return max(
                items,
                key=lambda item: sum(1 for tok in q_tokens if tok in text_fn(item).lower()),
            )

        examples = notes.get("examples") or []
        best_ex = _pick_best(examples, lambda e: f"{e.get('problem', '')} {e.get('answer', '')}")

        if mode == "example" and best_ex:
            lines = [
                f"**Worked Step-by-Step Example — {ch.get('title')}** ({grade} {subj})",
                "",
                f"• **Problem:** {best_ex.get('problem', '')}",
                "",
                "**Steps:**",
            ]
            for idx, st in enumerate(best_ex.get("steps") or [], start=1):
                lines.append(f"{idx}. {st}")
            if best_ex.get("answer"):
                lines.extend(["", f"• **Final Answer:** {best_ex['answer']}"])
            if notes.get("exam_tips"):
                lines.extend(["", f"• **Exam Tip:** {notes['exam_tips'][0]}"])
            return "\n".join(lines)

        lines = [header, ""]
        if notes.get("overview"):
            lines.append(notes["overview"])
            lines.append("")

        all_concepts = notes.get("key_concepts") or []
        if q_tokens and len(all_concepts) > 3:
            ranked_concepts = sorted(
                all_concepts,
                key=lambda c: sum(1 for tok in q_tokens if tok in str(c).lower()),
                reverse=True,
            )
            concepts = ranked_concepts[:3]
        else:
            concepts = all_concepts[:3]
        if concepts:
            lines.append("**Key Concepts:**")
            for c in concepts:
                lines.append(f"• {c}")
            lines.append("")

        rules = notes.get("formulas_or_rules") or []
        defs = notes.get("definitions") or []
        best_rule = _pick_best(rules, lambda r: f"{r.get('title', '')} {r.get('expression', '')} {r.get('note', '')}")
        best_def = _pick_best(defs, lambda d: f"{d.get('term', '')} {d.get('amharic', '')} {d.get('definition', '')}")
        if best_rule or best_def:
            lines.append("**Key Formula / Definition:**")
            if best_rule:
                lines.append(f"• **{best_rule.get('title', 'Core Rule')}:** {best_rule.get('expression', '')}")
                if best_rule.get("note"):
                    lines.append(f"  Note: {best_rule['note']}")
            if best_def:
                am = f" ({best_def['amharic']})" if best_def.get("amharic") else ""
                lines.append(f"• **{best_def.get('term', '')}**{am}: {best_def.get('definition', '')}")
            lines.append("")

        if best_ex:
            lines.append(f"**Worked Example:** {best_ex.get('problem', '')}")
            for idx, st in enumerate((best_ex.get("steps") or [])[:3], start=1):
                lines.append(f"{idx}. {st}")
            if best_ex.get("answer"):
                lines.append(f"• **Answer:** {best_ex['answer']}")
            lines.append("")

        if notes.get("exam_tips"):
            lines.append(f"**Exam Tip:** {notes['exam_tips'][0]}")
        return "\n".join(lines).strip()

    def _curriculum_fallback_response(
        self,
        query: str,
        subject: Optional[str] = None,
        grade_level: Optional[str] = None,
        history: Optional[list[dict[str, str]]] = None,
        language: Optional[str] = None,
    ) -> str:
        """High-quality pedagogical responses tailored to the Ethiopian MoE curriculum."""
        q_lower = query.lower().strip()
        norm_subj = self._normalize_subject(subject)

        # Resolve follow-up phrasing ("step-by-step", "practice", "example", "Ethiopian context")
        is_example_req = any(
            k in q_lower
            for k in (
                "step-by-step",
                "step by step",
                "worked example",
                "concrete example",
                "real-life example",
                "real life example",
                "ethiopian example",
            )
        )
        is_practice_req = any(
            k in q_lower for k in ("practice", "quiz me", "test me", "sample question")
        )
        direct_match = self._search_curriculum_unit(query, norm_subj, grade_level)
        prev_topic = self._get_previous_topic_query(history, query)
        effective_query = (
            query
            if direct_match
            else (
                prev_topic
                if (
                    prev_topic
                    and (
                        is_example_req
                        or is_practice_req
                        or "ethiopian context" in q_lower
                        or "deeper explanation" in q_lower
                    )
                )
                else query
            )
        )

        if is_practice_req:
            topic_label = norm_subj or "Curriculum Concept"
            qs = self._generate_fallback_questions(
                topic=effective_query[:60] if effective_query else topic_label,
                subject=norm_subj or "General Science",
                grade_level=grade_level or "Grade 10",
                count=1,
                difficulty="medium",
            )
            if qs:
                q_item = qs[0]
                opts = "\n".join(f"• {o['id'].upper()}) {o['text']}" for o in q_item["options"])
                return (
                    f"**Practice Question ({grade_level or 'Grades 8–12'} {norm_subj or 'Study Check'}):**\n\n"
                    f"{q_item['question_text']}\n\n"
                    f"{opts}\n\n"
                    f"• **Answer:** {q_item['correct_answer'].upper()}\n"
                    f"• **Explanation:** {q_item['explanation']}"
                )

        # Exact curated Q&A match (for exam questions & Quiz Me deeper explanations)
        from ai.curriculum_solver import (
            search_exam_question_bank,
            search_general_knowledge,
            solve_math_or_science_problem,
        )

        if not is_practice_req:
            solved = solve_math_or_science_problem(effective_query)
            if solved:
                return solved

            qa_match = search_exam_question_bank(effective_query, norm_subj)
            if qa_match:
                return qa_match

        # Direct curriculum match across all 48 Grade 8–12 MoE courses (326 chapters)
        chapter_match = self._search_curriculum_unit(effective_query, norm_subj, grade_level)
        if chapter_match:
            course, ch = chapter_match
            reply_text = self._format_chapter_tutor_reply(
                course,
                ch,
                mode="example" if is_example_req else "full",
                query=effective_query,
            )
            if language == "am" and not re.search(r"[\u1200-\u137F]", reply_text[:60]):
                reply_text = "**የአማርኛ የጥናት መመሪያ (Amharic Study Guide):**\n\n" + reply_text
            return reply_text

        # Curated general K-12 encyclopedia (covers core concepts across all subjects)
        gk_answer = search_general_knowledge(effective_query)
        if gk_answer:
            if language == "am":
                return "**የአማርኛ የጥናት መመሪያ (Amharic Study Guide):**\n\n" + gk_answer
            return gk_answer

        # Curated classic quick answers (clean Unicode, zero broken LaTeX)
        if "fraction" in effective_query.lower():
            return (
                "**Understanding Fractions Step-by-Step:**\n\n"
                "A fraction represents a part of a whole, written as **Numerator / Denominator** (e.g., 3/4).\n\n"
                "• **Numerator (top):** How many equal parts are taken.\n"
                "• **Denominator (bottom):** Total equal parts in the whole.\n\n"
                "**Adding Fractions with Same Denominators:**\n"
                "1. Keep the denominator the same.\n"
                "2. Add the numerators: 2/7 + 3/7 = (2 + 3)/7 = **5/7**.\n\n"
                "**Adding Fractions with Different Denominators:**\n"
                "1. Find the Least Common Multiple (LCM) of the denominators.\n"
                "2. Convert each fraction to the common denominator.\n"
                "3. Example: 1/2 + 1/3 → LCM is 6 → 3/6 + 2/6 = **5/6**.\n\n"
                "**Practice Tip:** Try solving 2/5 + 1/4 using LCM = 20 (answer: 13/20)."
            )

        if "quadratic" in effective_query.lower():
            return (
                "**Solving Quadratic Equations (ax² + bx + c = 0):**\n\n"
                "Three core methods in Ethiopian secondary mathematics:\n\n"
                "1. **Factoring:** For x² − 5x + 6 = 0, find two numbers multiplying to +6 and adding to −5 (−2 and −3):\n"
                "   (x − 2)(x − 3) = 0 ⇒ **x = 2 or x = 3**.\n\n"
                "2. **Quadratic Formula:**\n"
                "   x = [−b ± √(b² − 4ac)] / (2a)\n"
                "   • Discriminant Δ = b² − 4ac:\n"
                "   • Δ > 0: Two distinct real roots\n"
                "   • Δ = 0: One repeated real root\n"
                "   • Δ < 0: No real roots\n\n"
                "3. **Completing the Square:** Rewrite x² + bx = −c and add (b/2)² to both sides."
            )

        if "newton" in effective_query.lower():
            return (
                "**Newton's Three Laws of Motion:**\n\n"
                "1. **First Law (Inertia):** A body stays at rest or moves at constant velocity unless acted upon by a net external force.\n"
                "2. **Second Law (F_net = m · a):** Acceleration equals net force divided by mass (a = F_net / m). Pulling a 10 kg mass with 30 N accelerates it at 3 m/s².\n"
                "3. **Third Law (Action–Reaction):** For every action force, there is an equal in magnitude and opposite in direction reaction force on the interacting body.\n\n"
                "**Ethiopian Context:** When the Addis Ababa Light Rail brakes suddenly, standing passengers lurch forward due to inertia (1st Law)."
            )

        if "photosynthesis" in effective_query.lower():
            return (
                "**Photosynthesis in Plant Biology:**\n\n"
                "Plants convert solar energy into glucose inside **chloroplasts** containing **chlorophyll**:\n\n"
                "• **Balanced Equation:** 6CO₂ + 6H₂O + Light Energy → C₆H₁₂O₆ + 6O₂\n"
                "• **Stage 1 — Light-Dependent Reactions (Thylakoids):** Split water (releasing O₂!) and generate ATP + NADPH.\n"
                "• **Stage 2 — Calvin Cycle (Stroma):** Uses ATP and NADPH with RuBisCO to fix CO₂ into sugar.\n\n"
                "**Exam Tip:** In C4 Ethiopian crops like sorghum and maize, PEP carboxylase minimizes wasteful photorespiration in warm climates."
            )

        if "adwa" in effective_query.lower():
            return (
                "**The Battle of Adwa (March 1, 1896 / Yekatit 23, 1888 E.C.):**\n\n"
                "• **Cause:** Colonial expansion and the Italian-Amharic discrepancy in Article XVII of the 1889 Treaty of Wuchale.\n"
                "• **Leadership:** Emperor Menelik II and Empress Taytu Betul united over 100,000 patriots from all regions of Ethiopia.\n"
                "• **Outcome:** Decisive Ethiopian victory halting Italian colonization.\n"
                "• **Significance:** Preserved Ethiopian independence and inspired Pan-African liberation movements worldwide."
            )

        # Amharic queries
        if re.search(r"[\u1200-\u137F]", query) or "amharic" in q_lower or language == "am":
            return (
                "**የአማርኛ ቋንቋ እና ሰዋስው ማጠቃለያ:**\n\n"
                "በአማርኛ ቋንቋ የዓረፍተ ነገር አወቃቀር በዋነኝነት **ባለቤት + ተሳቢ + ማሰሪያ አንቀጽ (SOV)** ቅደም ተከተልን ይከተላል።\n\n"
                "• **ምሳሌ:** 'ተማሪው (ባለቤት) መጽሐፉን (ተሳቢ) አነበበ (ማሰሪያ አንቀጽ)::'\n"
                "• **ሥርዓተ ነጥቦች:**\n"
                "• **ሁለት ነጥብ (:)** — ቃላትን ለመለየት ያገለግላል\n"
                "• **አራት ነጥብ (::)** — የሙሉ ዓረፍተ ነገር ማብቂያ ምልክት ነው\n"
                "• **ይዘት ነጥብ (፤)** — የተያያዙ ሀሳቦችን ለማገናኘት ይጠቅማል\n\n"
                "ተጨማሪ የሰዋስው፣ የሂሳብ ወይም የሳይንስ ጥያቄ ካለዎት ይጠይቁኝ።"
            )

        # If a specific grade + subject was chosen without keyword hit, show real MoE chapters for that course!
        if norm_subj:
            catalog = self._get_curriculum_catalog()
            matched_course = next(
                (
                    c for c in catalog
                    if str(c.get("subject", "")).lower() == norm_subj.lower()
                    and (not grade_level or str(c.get("grade_level", "")).lower() == grade_level.lower())
                ),
                None,
            )
            if matched_course:
                units = matched_course.get("chapters", [])
                unit_lines = "\n".join(f"• {u['title']}" for u in units[:5])
                return (
                    f"**{matched_course['title']}** — Official MoE Units:\n\n"
                    f"Here are core chapters covered in {matched_course['grade_level']} {matched_course['subject']}:\n"
                    f"{unit_lines}\n\n"
                    f"Ask me about **'{query.strip()}'** with specific unit terms (for example, any topic name or formula above) for a worked step-by-step explanation!"
                )

        # Generic pedagogical response
        subj_str = f" in {norm_subj}" if norm_subj else ""
        grade_str = f" for {grade_level}" if grade_level else ""
        return (
            f"**Study Guide: {query.strip()}**{subj_str}{grade_str}\n\n"
            f"1. **Core Concept:** Identify the key definition, variables, and units tested in this topic.\n"
            f"2. **Method:** Write down the governing formula or rule before substituting numbers or analyzing cases.\n"
            f"3. **Exam Strategy:** Verify boundary conditions and compare units carefully.\n\n"
            f"Ask me to show a **worked example** or a **practice question** on a specific unit or formula to continue!"
        )

    def _generate_fallback_questions(
        self,
        topic: str,
        subject: Optional[str],
        grade_level: Optional[str],
        count: int,
        difficulty: str,
    ) -> list[dict[str, Any]]:
        import random

        norm_subj = self._normalize_subject(subject)
        try:
            from exam_banks import COMPREHENSIVE_60_EXAMS
            pool: list[dict[str, Any]] = []
            topic_tokens = {t for t in re.findall(r"[a-z0-9]{3,}", (topic or "").lower())}
            for exam in COMPREHENSIVE_60_EXAMS:
                ex_subj = str(exam.get("subject") or "")
                if norm_subj and ex_subj.lower() != norm_subj.lower():
                    continue
                for q in exam.get("questions", []):
                    q_copy = dict(q)
                    q_copy["_subject"] = ex_subj
                    pool.append(q_copy)
            if pool:
                topic_hits = [
                    q for q in pool
                    if any(tok in str(q.get("text", "")).lower() for tok in topic_tokens)
                ]
                chosen_src = topic_hits if len(topic_hits) >= count else pool
                picked = random.sample(chosen_src, min(count, len(chosen_src)))
                formatted: list[dict[str, Any]] = []
                for idx, q in enumerate(picked, start=1):
                    opts = []
                    for opt in q.get("options", []):
                        oid = str(opt.get("id") or "a")
                        otxt = str(opt.get("text") or "")
                        opts.append({"id": oid, "value": oid, "text": otxt, "label": otxt})
                    formatted.append({
                        "question_text": q.get("text", f"Question on {topic}"),
                        "question_type": "multiple_choice",
                        "difficulty": difficulty,
                        "subject": q.get("_subject") or norm_subj or "General",
                        "grade_level": grade_level or "Grade 10",
                        "options": opts,
                        "correct_answer": str(q.get("correct") or "a"),
                        "explanation": str(q.get("explanation") or f"Review {topic} principles."),
                        "marks": 1.0,
                        "display_order": idx,
                    })
                return formatted
        except Exception:
            pass

        questions = []
        templates = [
            (
                f"Which of the following best defines {topic}?",
                [
                    ("a", f"The fundamental principle governing {topic}"),
                    ("b", f"An unrelated physical phenomenon"),
                    ("c", f"A historical convention with no modern use"),
                    ("d", f"An obsolete measurement unit"),
                ],
                "a",
                f"{topic} is defined primarily by its foundational scientific/mathematical principles.",
            ),
            (
                f"What is the primary significance of studying {topic} in the Ethiopian curriculum?",
                [
                    ("a", f"To understand real-world systems and develop problem-solving analytical skills"),
                    ("b", f"Only for memorization without practical application"),
                    ("c", f"It applies only to theoretical simulations"),
                    ("d", f"It is superseded by ancient methods"),
                ],
                "a",
                f"Studying {topic} builds critical problem solving and analytical abilities.",
            ),
            (
                f"In the practical context of {topic}, which of the following statements is correct?",
                [
                    ("a", f"Results must be verified through logical deduction and experimental consistency"),
                    ("b", f"Variables have zero impact on the final outcome"),
                    ("c", f"Equations cannot be balanced under any condition"),
                    ("d", f"Properties remain entirely random"),
                ],
                "a",
                f"Systematic validation ensures accurate conclusions in {topic}.",
            ),
        ]
        for i in range(min(count, len(templates))):
            stem, opts_raw, correct, expl = templates[i]
            opts = [{"id": o[0], "value": o[0], "text": o[1], "label": o[1]} for o in opts_raw]
            questions.append({
                "question_text": stem,
                "question_type": "multiple_choice",
                "difficulty": difficulty,
                "subject": subject or "General",
                "grade_level": grade_level or "Grade 10",
                "options": opts,
                "correct_answer": correct,
                "explanation": expl,
                "marks": 1.0,
                "display_order": i + 1,
            })
        return questions


# Global singleton instance
gemini_client = GeminiClient()
