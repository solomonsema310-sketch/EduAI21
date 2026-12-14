# -*- coding: utf-8 -*-
"""Complete Ethiopian Ministry of Education (MoE) Curriculum Chapters (Grades 8–12)."""

from __future__ import annotations

import re
from typing import Any


def _slugify(value: str) -> str:
    cleaned = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return cleaned[:96] or "unit"


def u(
    course_slug: str,
    unit_num: int,
    unit_title: str,
    objectives: list[str],
    overview: str,
    concepts: list[str],
    definitions: list[tuple[str, str, str]],
    formulas: list[tuple[str, str, str]],
    example: tuple[str, str, list[str], str],
    summary: str,
    exam_tips: list[str],
    duration: int = 45,
) -> dict[str, Any]:
    """Construct a complete, exam-ready Ethiopian curriculum unit/chapter."""
    full_title = f"Unit {unit_num}: {unit_title}"
    slug = f"{course_slug}-unit-{unit_num}-{_slugify(unit_title)}"[:110]
    structured_notes: dict[str, Any] = {
        "unit_number": unit_num,
        "learning_objectives": objectives,
        "overview": overview,
        "key_concepts": concepts,
        "definitions": [
            {"term": t, "amharic": am, "definition": d}
            for t, am, d in definitions
        ],
        "formulas_or_rules": [
            {"title": title, "expression": expr, "note": note}
            for title, expr, note in formulas
        ],
        "examples": [
            {
                "title": example[0],
                "problem": example[1],
                "steps": example[2],
                "answer": example[3],
            }
        ],
        "summary": summary,
        "exam_tips": exam_tips,
        "takeaways": exam_tips,
    }
    return {
        "unit_number": unit_num,
        "title": full_title,
        "slug": slug,
        "duration": duration,
        "structured_notes": structured_notes,
        "content_text": format_chapter_markdown(structured_notes),
    }


def format_chapter_markdown(notes: dict[str, Any]) -> str:
    """Format a structured chapter dictionary into clean Markdown study notes."""
    parts: list[str] = []

    objs = notes.get("learning_objectives") or []
    if objs:
        parts.append("## 1. Learning Objectives\n" + "\n".join(f"• {o}" for o in objs))

    overview = str(notes.get("overview") or "").strip()
    concepts = notes.get("key_concepts") or []
    if overview or concepts:
        block = "## 2. Detailed Explanation & Core Concepts\n"
        if overview:
            block += overview + ("\n\n" if concepts else "")
        if concepts:
            block += "\n".join(f"• {c}" for c in concepts)
        parts.append(block.strip())

    defs = notes.get("definitions") or []
    rules = notes.get("formulas_or_rules") or []
    if defs or rules:
        lines: list[str] = []
        for item in defs:
            term = item.get("term", "")
            amharic = item.get("amharic", "")
            definition = item.get("definition", "")
            label = f"**{term}** ({amharic})" if amharic else f"**{term}**"
            lines.append(f"• {label}: {definition}")
        for r in rules:
            lines.append(f"**{r.get('title', 'Formula / Law')}**: `{r.get('expression', '')}`")
            if r.get("note"):
                lines.append(f"  _Note: {r['note']}_")
        parts.append("## 3. Key Formulas, Laws & Definitions\n" + "\n".join(lines))

    examples = notes.get("examples") or []
    if examples:
        ex_lines: list[str] = []
        for ex in examples:
            ex_lines.append(f"### {ex.get('title', 'Worked Example')}")
            ex_lines.append(f"**Problem:** {ex.get('problem', '')}")
            for idx, step in enumerate(ex.get("steps") or [], start=1):
                ex_lines.append(f"{idx}. {step}")
            if ex.get("answer"):
                ex_lines.append(f"**Answer:** {ex['answer']}")
        parts.append("## 4. Worked Step-by-Step Examples\n" + "\n".join(ex_lines))

    summary = str(notes.get("summary") or "").strip()
    tips = notes.get("exam_tips") or notes.get("takeaways") or []
    if summary or tips:
        block = "## 5. Chapter Summary & Exam Review Tips\n"
        if summary:
            block += summary + ("\n\n" if tips else "")
        if tips:
            block += "\n".join(f"✓ {t}" for t in tips)
        parts.append(block.strip())

    return "\n\n".join(parts)


def get_all_full_curriculum_courses() -> list[dict[str, Any]]:
    """Aggregate all Grade 8–12 MoE curriculum courses and full unit notes."""
    from curriculum_chapters.grade8 import GRADE_8_COURSES
    from curriculum_chapters.grade9 import GRADE_9_COURSES
    from curriculum_chapters.grade10 import GRADE_10_COURSES
    from curriculum_chapters.grade11 import GRADE_11_COURSES
    from curriculum_chapters.grade12 import GRADE_12_COURSES

    return [
        *GRADE_8_COURSES,
        *GRADE_9_COURSES,
        *GRADE_10_COURSES,
        *GRADE_11_COURSES,
        *GRADE_12_COURSES,
    ]
