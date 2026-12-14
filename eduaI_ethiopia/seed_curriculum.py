import os
import sys
from datetime import datetime, timezone

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)

from database.connection import SessionLocal
from models.course import Course, Enrollment, Lesson, LessonProgress
from models.quiz import Quiz, Question
from models.user import User
from curriculum_catalog import CURRICULUM_COURSES, STANDALONE_NATIONAL_EXAMS
from curriculum_chapters import get_all_full_curriculum_courses
from curriculum_notes_data import (
    format_structured_notes_markdown,
    get_structured_notes_for_lesson,
)
from exam_banks import COMPREHENSIVE_60_EXAMS

def now():
    return datetime.now(timezone.utc)

def format_options(raw_options):
    formatted = []
    for opt in raw_options:
        if isinstance(opt, dict):
            opt_id = opt.get("id") or opt.get("value") or "a"
            opt_text = opt.get("text") or opt.get("label") or str(opt)
            formatted.append({
                "id": str(opt_id),
                "value": str(opt_id),
                "text": str(opt_text),
                "label": str(opt_text),
            })
        else:
            opt_str = str(opt)
            formatted.append({
                "id": opt_str,
                "value": opt_str,
                "text": opt_str,
                "label": opt_str,
            })
    return formatted

def seed_curriculum():
    db = SessionLocal()
    try:
        author = db.query(User).filter(User.role.in_(["teacher", "system_admin"])).first()
        author_id = author.id if author else 1
        print(f"Seeding Ethiopian Curriculum (Grade 8 - Grade 12) with author_id={author_id}...")

        courses_created = 0
        lessons_created = 0
        quizzes_created = 0
        questions_created = 0

        # 1. Seed Courses, Lessons & Course Quizzes
        for cdata in CURRICULUM_COURSES:
            course = db.query(Course).filter(Course.slug == cdata["slug"]).first()
            if not course:
                course = Course(
                    title=cdata["title"],
                    slug=cdata["slug"],
                    subject=cdata["subject"],
                    grade_level=cdata["grade_level"],
                    difficulty=cdata.get("difficulty", "medium"),
                    language="English" if cdata["subject"] != "Amharic" else "Amharic",
                    short_description=cdata["short_description"],
                    description=cdata["description"],
                    teacher_id=author_id,
                    created_by=author_id,
                    is_published=True,
                    is_featured=True,
                    is_free=True,
                    duration_hours=len(cdata.get("lessons", [])) * 0.75,
                    total_lessons=len(cdata.get("lessons", [])),
                    total_quizzes=1 if cdata.get("quiz") else 0,
                    status="published",
                    category="Secondary Education" if cdata["grade_level"] != "Grade 8" else "Primary Education",
                    learning_objectives=[f"Master core concepts in {cdata['title']}", "Prepare for national model examinations"],
                    curriculum_outline=[l["title"] for l in cdata.get("lessons", [])],
                    created_at=now(),
                    updated_at=now(),
                )
                db.add(course)
                db.flush()
                courses_created += 1
            else:
                course.title = cdata["title"]
                course.is_published = True
                course.status = "published"
                course.grade_level = cdata["grade_level"]
                course.subject = cdata["subject"]
                course.short_description = cdata["short_description"]
                course.description = cdata["description"]
                db.flush()

            # Add lessons with structured study notes
            lessons = cdata.get("lessons", [])
            for idx, ldata in enumerate(lessons, start=1):
                structured = get_structured_notes_for_lesson(
                    title=ldata["title"],
                    subject=cdata["subject"],
                    grade_level=cdata["grade_level"],
                    raw_text=ldata.get("content_text", ""),
                )
                formatted_md = format_structured_notes_markdown(structured)
                lesson = db.query(Lesson).filter(Lesson.course_id == course.id, Lesson.slug == ldata["slug"]).first()
                if not lesson:
                    lesson = Lesson(
                        course_id=course.id,
                        title=ldata["title"],
                        slug=ldata["slug"],
                        description=structured.get("overview") or f"Core curriculum lesson: {ldata['title']}.",
                        content_text=formatted_md,
                        content_html=f"<p>{structured.get('overview', '')}</p>",
                        lesson_order=idx,
                        section=cdata["subject"],
                        duration_minutes=ldata.get("duration", 40),
                        is_published=True,
                        learning_objectives=structured.get("takeaways", []),
                        additional_metadata={"structured_notes": structured},
                        created_at=now(),
                        updated_at=now(),
                    )
                    db.add(lesson)
                    lessons_created += 1
                else:
                    lesson.description = structured.get("overview") or lesson.description
                    lesson.content_text = formatted_md
                    lesson.learning_objectives = structured.get("takeaways", [])
                    meta = dict(lesson.additional_metadata or {})
                    meta["structured_notes"] = structured
                    lesson.additional_metadata = meta
                    lesson.is_published = True
                    lesson.duration_minutes = ldata.get("duration", 40)
                    lesson.lesson_order = idx

            db.flush()
            course.total_lessons = db.query(Lesson).filter(Lesson.course_id == course.id).count()

            # Add course quiz
            qdata = cdata.get("quiz")
            if qdata:
                quiz = db.query(Quiz).filter(Quiz.slug == qdata["slug"]).first()
                if not quiz:
                    quiz = Quiz(
                        course_id=course.id,
                        teacher_id=author_id,
                        title=qdata["title"],
                        slug=qdata["slug"],
                        description=qdata["description"],
                        instructions="Read each question carefully and select the best answer.",
                        quiz_type="standard",
                        difficulty=cdata.get("difficulty", "medium"),
                        subject=cdata["subject"],
                        grade_level=cdata["grade_level"],
                        time_limit_minutes=30,
                        passing_score_percent=60.0,
                        max_attempts=10,
                        show_correct_answers=True,
                        show_explanations=True,
                        is_published=True,
                        published_at=now(),
                        created_at=now(),
                        updated_at=now(),
                    )
                    db.add(quiz)
                    db.flush()
                    quizzes_created += 1
                else:
                    quiz.is_published = True
                    quiz.course_id = course.id
                    quiz.grade_level = cdata["grade_level"]
                    quiz.subject = cdata["subject"]

                course.total_quizzes = 1

                # Add questions
                for q_idx, q_item in enumerate(qdata.get("questions", []), start=1):
                    quest = db.query(Question).filter(
                        Question.quiz_id == quiz.id,
                        Question.question_text == q_item["text"]
                    ).first()
                    opts = format_options(q_item["options"])
                    if not quest:
                        quest = Question(
                            quiz_id=quiz.id,
                            question_type="multiple_choice",
                            difficulty=cdata.get("difficulty", "medium"),
                            subject=cdata["subject"],
                            grade_level=cdata["grade_level"],
                            question_text=q_item["text"],
                            question_html=f"<p>{q_item['text']}</p>",
                            options=opts,
                            correct_answer=q_item["correct"],
                            explanation=q_item.get("explanation", f"Correct answer is {q_item['correct']}"),
                            marks=1.0,
                            display_order=q_idx,
                            is_active=True,
                            created_at=now(),
                            updated_at=now(),
                        )
                        db.add(quest)
                        questions_created += 1
                    else:
                        quest.options = opts
                        quest.correct_answer = q_item["correct"]
                        quest.explanation = q_item.get("explanation", f"Correct answer is {q_item['correct']}")
                        quest.is_active = True

        # 2. Seed Standalone National Model Examinations & All-Subject 60-Question Exams
        print("\nSeeding Standalone National & Comprehensive 60-Question Subject Examinations...")
        all_standalone = list(STANDALONE_NATIONAL_EXAMS) + list(COMPREHENSIVE_60_EXAMS)
        for ex in all_standalone:
            quiz = db.query(Quiz).filter(Quiz.slug == ex["slug"]).first()
            if not quiz:
                quiz = Quiz(
                    course_id=None,
                    teacher_id=author_id,
                    title=ex["title"],
                    slug=ex["slug"],
                    description=ex["description"],
                    instructions=ex.get("instructions", "Answer all multiple-choice questions."),
                    quiz_type="national_exam",
                    difficulty=ex.get("difficulty", "hard"),
                    subject=ex["subject"],
                    grade_level=ex["grade_level"],
                    time_limit_minutes=ex.get("time_limit_minutes", 60),
                    passing_score_percent=ex.get("passing_score_percent", 60.0),
                    max_attempts=ex.get("max_attempts", 10),
                    show_correct_answers=True,
                    show_explanations=True,
                    is_published=True,
                    published_at=now(),
                    created_at=now(),
                    updated_at=now(),
                )
                db.add(quiz)
                db.flush()
                quizzes_created += 1
            else:
                quiz.title = ex["title"]
                quiz.description = ex["description"]
                quiz.instructions = ex.get("instructions", quiz.instructions)
                quiz.time_limit_minutes = ex.get("time_limit_minutes", 60)
                quiz.is_published = True
                quiz.course_id = None
                quiz.grade_level = ex["grade_level"]
                quiz.subject = ex["subject"]

            for q_idx, q_item in enumerate(ex.get("questions", []), start=1):
                quest = db.query(Question).filter(
                    Question.quiz_id == quiz.id,
                    Question.question_text == q_item["text"]
                ).first()
                opts = format_options(q_item["options"])
                if not quest:
                    quest = Question(
                        quiz_id=quiz.id,
                        question_type="multiple_choice",
                        difficulty=ex.get("difficulty", "hard"),
                        subject=ex["subject"],
                        grade_level=ex["grade_level"],
                        question_text=q_item["text"],
                        question_html=f"<p>{q_item['text']}</p>",
                        options=opts,
                        correct_answer=q_item["correct"],
                        explanation=q_item.get("explanation", f"Correct answer is {q_item['correct']}"),
                        marks=1.0,
                        display_order=q_idx,
                        is_active=True,
                        created_at=now(),
                        updated_at=now(),
                    )
                    db.add(quest)
                    questions_created += 1
                else:
                    quest.options = opts
                    quest.correct_answer = q_item["correct"]
                    quest.explanation = q_item.get("explanation", f"Correct answer is {q_item['correct']}")
                    quest.display_order = q_idx
                    quest.is_active = True

        # 2b. Deduplicate duplicate (grade_level, subject) courses & sync ALL 48 Grade 8–12 MoE courses/chapters
        full_courses = get_all_full_curriculum_courses()
        canonical_slugs_by_key = {
            (c["grade_level"], c["subject"]): c["slug"]
            for c in full_courses
        }

        # Merge any duplicate active/published courses sharing the same (grade_level, subject)
        existing_active = (
            db.query(Course)
            .filter(Course.deleted_at.is_(None))
            .order_by(Course.id)
            .all()
        )
        by_key: dict[tuple[str, str], list[Course]] = {}
        for c in existing_active:
            if not c.is_published and (c.title or "").lower().startswith(("verify", "verification")):
                continue
            key = (c.grade_level or "", c.subject or "")
            by_key.setdefault(key, []).append(c)

        courses_merged = 0
        for key, group in by_key.items():
            if len(group) <= 1:
                continue
            target_slug = canonical_slugs_by_key.get(key)
            keeper = next((c for c in group if c.slug == target_slug), None)
            if keeper is None:
                keeper = next((c for c in group if c.is_published), group[0])
            for dup in group:
                if dup.id == keeper.id:
                    continue
                # Reassign quizzes to keeper course
                db.query(Quiz).filter(Quiz.course_id == dup.id).update(
                    {"course_id": keeper.id},
                    synchronize_session=False,
                )
                # Reassign enrollments safely without unique constraint collisions
                dup_enrolls = db.query(Enrollment).filter(Enrollment.course_id == dup.id).all()
                for enr in dup_enrolls:
                    already = (
                        db.query(Enrollment)
                        .filter(Enrollment.course_id == keeper.id, Enrollment.user_id == enr.user_id)
                        .first()
                    )
                    if already:
                        db.delete(enr)
                    else:
                        enr.course_id = keeper.id
                dup.is_published = False
                dup.is_featured = False
                dup.status = "archived"
                db.query(Lesson).filter(Lesson.course_id == dup.id).update(
                    {"is_published": False},
                    synchronize_session=False,
                )
                courses_merged += 1

        db.flush()

        # Sync authoritative MoE Grades 8–12 courses and Units 1..N chapters
        chapters_synced = 0
        for cdata in full_courses:
            course = db.query(Course).filter(Course.slug == cdata["slug"]).first()
            if not course:
                course = (
                    db.query(Course)
                    .filter(
                        Course.grade_level == cdata["grade_level"],
                        Course.subject == cdata["subject"],
                        Course.deleted_at.is_(None),
                        Course.is_published.is_(True),
                    )
                    .first()
                )
            chapters = cdata.get("chapters", [])
            outline = [ch["title"] for ch in chapters]
            first_objectives = (
                chapters[0]["structured_notes"].get("learning_objectives", [])
                if chapters
                else [f"Master all units of {cdata['title']}"]
            )
            total_minutes = sum(int(ch.get("duration", 45)) for ch in chapters)

            if not course:
                course = Course(
                    title=cdata["title"],
                    slug=cdata["slug"],
                    subject=cdata["subject"],
                    grade_level=cdata["grade_level"],
                    difficulty=cdata.get("difficulty", "medium"),
                    language="English" if cdata["subject"] != "Amharic" else "Amharic",
                    short_description=cdata["short_description"],
                    description=cdata["description"],
                    teacher_id=author_id,
                    created_by=author_id,
                    is_published=True,
                    is_featured=True,
                    is_free=True,
                    duration_hours=round(total_minutes / 60.0, 2),
                    total_lessons=len(chapters),
                    total_quizzes=1,
                    status="published",
                    category="Secondary Education" if cdata["grade_level"] != "Grade 8" else "Primary Education",
                    learning_objectives=first_objectives,
                    curriculum_outline=outline,
                    created_at=now(),
                    updated_at=now(),
                )
                db.add(course)
                db.flush()
                courses_created += 1
            else:
                course.title = cdata["title"]
                course.slug = cdata["slug"]
                course.subject = cdata["subject"]
                course.grade_level = cdata["grade_level"]
                course.difficulty = cdata.get("difficulty", course.difficulty or "medium")
                course.language = "English" if cdata["subject"] != "Amharic" else "Amharic"
                course.short_description = cdata["short_description"]
                course.description = cdata["description"]
                course.is_published = True
                course.is_featured = True
                course.is_free = True
                course.status = "published"
                course.duration_hours = round(total_minutes / 60.0, 2)
                course.total_lessons = len(chapters)
                course.learning_objectives = first_objectives
                course.curriculum_outline = outline
                course.updated_at = now()
                db.flush()

            synced_lesson_ids: set[int] = set()
            for ch in chapters:
                notes = ch["structured_notes"]
                unit_sec = f"Unit {ch['unit_number']}"
                lesson = (
                    db.query(Lesson)
                    .filter(Lesson.course_id == course.id, Lesson.slug == ch["slug"])
                    .first()
                )
                if not lesson:
                    lesson = (
                        db.query(Lesson)
                        .filter(
                            Lesson.course_id == course.id,
                            Lesson.lesson_order == ch["unit_number"],
                            Lesson.section == unit_sec,
                        )
                        .first()
                    )
                if not lesson:
                    lesson = Lesson(
                        course_id=course.id,
                        title=ch["title"],
                        slug=ch["slug"],
                        description=notes.get("overview") or ch["title"],
                        content_text=ch["content_text"],
                        content_html=f"<p>{notes.get('overview', '')}</p>",
                        lesson_order=ch["unit_number"],
                        section=unit_sec,
                        duration_minutes=ch.get("duration", 45),
                        is_published=True,
                        learning_objectives=notes.get("learning_objectives", []),
                        additional_metadata={"structured_notes": notes, "moe_unit": ch["unit_number"]},
                        created_at=now(),
                        updated_at=now(),
                    )
                    db.add(lesson)
                    db.flush()
                    lessons_created += 1
                else:
                    lesson.title = ch["title"]
                    lesson.slug = ch["slug"]
                    lesson.description = notes.get("overview") or lesson.description
                    lesson.content_text = ch["content_text"]
                    lesson.content_html = f"<p>{notes.get('overview', '')}</p>"
                    lesson.lesson_order = ch["unit_number"]
                    lesson.section = unit_sec
                    lesson.duration_minutes = ch.get("duration", 45)
                    lesson.is_published = True
                    lesson.learning_objectives = notes.get("learning_objectives", [])
                    meta = dict(lesson.additional_metadata or {})
                    meta["structured_notes"] = notes
                    meta["moe_unit"] = ch["unit_number"]
                    lesson.additional_metadata = meta
                    lesson.updated_at = now()
                synced_lesson_ids.add(lesson.id)
                chapters_synced += 1

            # Archive/unpublish obsolete pre-upgrade lessons for this canonical course
            stale_lessons = (
                db.query(Lesson)
                .filter(Lesson.course_id == course.id, ~Lesson.id.in_(synced_lesson_ids))
                .all()
            )
            for stale in stale_lessons:
                stale.is_published = False

        # 3. Enrich remaining legacy curriculum lessons cleanly, deduplicate duplicates, and normalize order
        all_courses = db.query(Course).filter(Course.deleted_at.is_(None)).all()
        enriched_lessons = 0
        deduped_lessons = 0
        for course in all_courses:
            title_lower = (course.title or "").lower()
            lesson_list = (
                db.query(Lesson)
                .filter(Lesson.course_id == course.id)
                .order_by(Lesson.lesson_order, Lesson.id)
                .all()
            )
            if (title_lower.startswith("verify ") or title_lower.startswith("verification ")) and not lesson_list:
                course.is_published = False
                course.status = "draft"
                continue

            published_lessons = [
                l for l in lesson_list if l.is_published
            ]
            seen_titles: dict[str, Lesson] = {}
            canonical_lessons: list[Lesson] = []
            for l in published_lessons:
                norm_title = (l.title or "").strip().lower()
                if norm_title in seen_titles:
                    keeper = seen_titles[norm_title]
                    # Preserve any existing student completion rows onto the canonical lesson
                    db.query(LessonProgress).filter(LessonProgress.lesson_id == l.id).update(
                        {"lesson_id": keeper.id},
                        synchronize_session=False,
                    )
                    l.is_published = False
                    deduped_lessons += 1
                    continue
                seen_titles[norm_title] = l
                canonical_lessons.append(l)

            for seq_idx, l in enumerate(canonical_lessons, start=1):
                existing_notes = (
                    (l.additional_metadata or {}).get("structured_notes")
                    if isinstance(l.additional_metadata, dict)
                    else None
                )
                if isinstance(existing_notes, dict) and existing_notes.get("learning_objectives"):
                    l.lesson_order = seq_idx
                    l.is_published = True
                    continue

                structured = get_structured_notes_for_lesson(
                    title=l.title or "",
                    subject=course.subject or "Curriculum",
                    grade_level=course.grade_level or "Grade 10",
                    raw_text=l.content_text or "",
                )
                l.lesson_order = seq_idx
                l.is_published = True
                l.description = structured.get("overview") or l.description
                l.content_text = format_structured_notes_markdown(structured)
                l.learning_objectives = structured.get("takeaways", [])
                meta = dict(l.additional_metadata or {})
                meta["structured_notes"] = structured
                l.additional_metadata = meta
                enriched_lessons += 1

            course.total_lessons = len(canonical_lessons)
            course.curriculum_outline = [l.title for l in canonical_lessons]

        # 4. Ensure EVERY published Grade 8–12 course has an active Quiz, add Agriculture standalone exam, & activate all quizzes
        exam_questions_by_subject: dict[str, list[dict]] = {}
        for ex in COMPREHENSIVE_60_EXAMS:
            subj_key = str(ex.get("subject") or "").strip().lower()
            exam_questions_by_subject.setdefault(subj_key, []).extend(ex.get("questions", []))

        def _build_course_unit_questions(course_obj: Course) -> list[dict]:
            subj_lower = (course_obj.subject or "").strip().lower()
            bank_qs = exam_questions_by_subject.get(subj_lower, [])
            picked: list[dict] = []
            if bank_qs:
                # Offset slice cleanly by course_obj.id so different grades don't get identical slices
                offset = (course_obj.id * 5) % len(bank_qs)
                rotated = bank_qs[offset:] + bank_qs[:offset]
                for item in rotated[:5]:
                    picked.append({
                        "text": item["text"],
                        "options": format_options(item["options"]),
                        "correct": item["correct"],
                        "explanation": item.get("explanation", "Review the corresponding Ethiopian curriculum unit."),
                    })
                return picked

            # Build real curriculum questions directly from the course's published MoE units (e.g., Agriculture)
            c_lessons = (
                db.query(Lesson)
                .filter(Lesson.course_id == course_obj.id, Lesson.is_published.is_(True))
                .order_by(Lesson.lesson_order, Lesson.id)
                .all()
            )
            distractors = [
                "An unrelated industrial chemical procedure",
                "A purely ornamental urban landscaping method",
                "An unverified superstition without field evidence",
            ]
            for cl in c_lessons[:5]:
                sn = (cl.additional_metadata or {}).get("structured_notes") if isinstance(cl.additional_metadata, dict) else {}
                defs = sn.get("definitions") or []
                if defs:
                    d = defs[0]
                    term = d.get("term", cl.title)
                    ans_text = d.get("definition", cl.description or cl.title)
                    opts = format_options([
                        {"id": "a", "text": ans_text},
                        {"id": "b", "text": distractors[0]},
                        {"id": "c", "text": distractors[1]},
                        {"id": "d", "text": distractors[2]},
                    ])
                    picked.append({
                        "text": f"[{course_obj.grade_level} {course_obj.subject}] Which description best defines '{term}' in {cl.title}?",
                        "options": opts,
                        "correct": "a",
                        "explanation": f"{term}: {ans_text}",
                    })
                elif sn.get("examples"):
                    ex_item = sn["examples"][0]
                    opts = format_options([
                        {"id": "a", "text": ex_item.get("answer", cl.title)},
                        {"id": "b", "text": "Zero measurable effect under field conditions"},
                        {"id": "c", "text": "Only valid outside Ethiopian agro-ecologies"},
                        {"id": "d", "text": "None of the above"},
                    ])
                    picked.append({
                        "text": f"[{course_obj.grade_level} {course_obj.subject}] {ex_item.get('problem', cl.title)}",
                        "options": opts,
                        "correct": "a",
                        "explanation": ex_item.get("answer", "Verify using the worked unit steps."),
                    })
            return picked

        published_courses = (
            db.query(Course)
            .filter(Course.is_published.is_(True), Course.deleted_at.is_(None))
            .order_by(Course.id)
            .all()
        )
        for pc in published_courses:
            existing_q = (
                db.query(Quiz)
                .filter(Quiz.course_id == pc.id, Quiz.deleted_at.is_(None))
                .first()
            )
            if not existing_q:
                q_slug = f"{pc.slug}-assessment"
                existing_q = db.query(Quiz).filter(Quiz.slug == q_slug).first()
                if not existing_q:
                    unit_qs = _build_course_unit_questions(pc)
                    if unit_qs:
                        existing_q = Quiz(
                            course_id=pc.id,
                            teacher_id=author_id,
                            title=f"{pc.grade_level} {pc.subject} Practice Exam",
                            slug=q_slug,
                            description=f"Curriculum-aligned practice assessment covering {pc.grade_level} {pc.subject} units.",
                            instructions="Select the best answer for each question aligned with Ethiopian MoE textbooks.",
                            quiz_type="practice",
                            difficulty=pc.difficulty or "medium",
                            subject=pc.subject,
                            grade_level=pc.grade_level,
                            time_limit_minutes=30,
                            passing_score_percent=50.0,
                            max_attempts=20,
                            shuffle_questions=True,
                            shuffle_options=True,
                            show_correct_answers=True,
                            show_explanations=True,
                            allow_backtracking=True,
                            is_published=True,
                            published_at=now(),
                            created_at=now(),
                            updated_at=now(),
                        )
                        db.add(existing_q)
                        db.flush()
                        quizzes_created += 1
                        for q_idx, q_item in enumerate(unit_qs, start=1):
                            db.add(
                                Question(
                                    quiz_id=existing_q.id,
                                    question_type="multiple_choice",
                                    difficulty=pc.difficulty or "medium",
                                    subject=pc.subject,
                                    grade_level=pc.grade_level,
                                    question_text=q_item["text"],
                                    question_html=f"<p>{q_item['text']}</p>",
                                    options=q_item["options"],
                                    correct_answer=q_item["correct"],
                                    explanation=q_item["explanation"],
                                    marks=1.0,
                                    display_order=q_idx,
                                    is_active=True,
                                    created_at=now(),
                                    updated_at=now(),
                                )
                            )
                            questions_created += 1

        # Add standalone Agriculture National Practice Exam (Grades 11–12 units) if missing
        agri_slug = "agriculture-national-curriculum-exam"
        agri_quiz = db.query(Quiz).filter(Quiz.slug == agri_slug).first()
        if not agri_quiz:
            agri_courses = (
                db.query(Course)
                .filter(Course.subject == "Agriculture", Course.is_published.is_(True), Course.deleted_at.is_(None))
                .all()
            )
            agri_qs = []
            for ac in agri_courses:
                c_lessons = (
                    db.query(Lesson)
                    .filter(Lesson.course_id == ac.id, Lesson.is_published.is_(True))
                    .order_by(Lesson.lesson_order, Lesson.id)
                    .all()
                )
                for cl in c_lessons:
                    sn = (cl.additional_metadata or {}).get("structured_notes") if isinstance(cl.additional_metadata, dict) else {}
                    defs = sn.get("definitions") or []
                    if defs:
                        d = defs[0]
                        ans_text = d.get("definition", cl.description or cl.title)
                        agri_qs.append({
                            "text": f"In {ac.grade_level} Agriculture ({cl.title}), what is '{d.get('term', cl.title)}'?",
                            "options": format_options([
                                {"id": "a", "text": ans_text},
                                {"id": "b", "text": "Unregulated burning of vegetative residue"},
                                {"id": "c", "text": "Ignoring soil organic matter and crop rotation"},
                                {"id": "d", "text": "Manual harvesting without dry moisture testing"},
                            ]),
                            "correct": "a",
                            "explanation": f"{d.get('term', '')}: {ans_text}",
                        })
            if agri_qs:
                agri_quiz = Quiz(
                    course_id=None,
                    teacher_id=author_id,
                    title="Agriculture Comprehensive Model Exam (Grades 11–12)",
                    slug=agri_slug,
                    description="Complete Ethiopian MoE Agriculture examination covering crop production, soil conservation, agroforestry, livestock, and beekeeping.",
                    instructions="Answer all questions based on Grades 11–12 Ethiopian Ministry of Education Agriculture curriculum.",
                    quiz_type="exam",
                    difficulty="medium",
                    subject="Agriculture",
                    grade_level="Grade 12",
                    time_limit_minutes=45,
                    passing_score_percent=50.0,
                    max_attempts=20,
                    shuffle_questions=True,
                    shuffle_options=True,
                    show_correct_answers=True,
                    show_explanations=True,
                    allow_backtracking=True,
                    is_published=True,
                    published_at=now(),
                    created_at=now(),
                    updated_at=now(),
                )
                db.add(agri_quiz)
                db.flush()
                quizzes_created += 1
                for q_idx, q_item in enumerate(agri_qs, start=1):
                    db.add(
                        Question(
                            quiz_id=agri_quiz.id,
                            question_type="multiple_choice",
                            difficulty="medium",
                            subject="Agriculture",
                            grade_level="Grade 12",
                            question_text=q_item["text"],
                            question_html=f"<p>{q_item['text']}</p>",
                            options=q_item["options"],
                            correct_answer=q_item["correct"],
                            explanation=q_item["explanation"],
                            marks=1.0,
                            display_order=q_idx,
                            is_active=True,
                            created_at=now(),
                            updated_at=now(),
                        )
                    )
                    questions_created += 1

        # Activate ALL non-deleted quizzes and their questions cleanly
        active_course_by_key = {
            (pc.grade_level or "", pc.subject or ""): pc.id
            for pc in published_courses
        }
        all_quizzes = db.query(Quiz).filter(Quiz.deleted_at.is_(None)).all()
        for qz in all_quizzes:
            q_count = db.query(Question).filter(Question.quiz_id == qz.id, Question.deleted_at.is_(None)).count()
            if q_count == 0:
                continue
            if qz.course_id is not None:
                parent_course = db.get(Course, qz.course_id)
                if parent_course is None or not parent_course.is_published or parent_course.deleted_at is not None:
                    qz.course_id = active_course_by_key.get((qz.grade_level or "", qz.subject or ""))
            db.query(Question).filter(Question.quiz_id == qz.id, Question.deleted_at.is_(None)).update(
                {"is_active": True},
                synchronize_session=False,
            )
            qz.is_published = True
            qz.allow_backtracking = True
            qz.show_correct_answers = True
            qz.show_explanations = True
            if (qz.max_attempts or 0) < 20:
                qz.max_attempts = 20

        db.commit()
        print("\n=== Curriculum Seeding Summary ===")
        print(f"  New Courses added:     {courses_created}")
        print(f"  Duplicate Courses merged: {courses_merged}")
        print(f"  MoE Chapters synced:   {chapters_synced}")
        print(f"  New Lessons added:     {lessons_created}")
        print(f"  Enriched Legacy:       {enriched_lessons}")
        print(f"  Deduplicated Lessons:  {deduped_lessons}")
        print(f"  New Quizzes added:   {quizzes_created}")
        print(f"  New Questions added: {questions_created}")

        # Summary of all published courses
        grades = ["Grade 8", "Grade 9", "Grade 10", "Grade 11", "Grade 12"]
        print("\nTotal Published Curriculum Overview:")
        for g in grades:
            c_g = db.query(Course).filter(Course.grade_level == g, Course.is_published.is_(True), Course.deleted_at.is_(None)).all()
            q_g = db.query(Quiz).filter(Quiz.grade_level == g).all()
            print(f"  {g}: {len(c_g)} courses ({', '.join([c.subject for c in c_g])}) | {len(q_g)} quizzes")

        standalone = db.query(Quiz).filter(Quiz.course_id.is_(None)).all()
        print(f"\nStandalone National Model Exams ({len(standalone)}):")
        for q in standalone:
            n_q = db.query(Question).filter(Question.quiz_id == q.id).count()
            print(f"  - [{q.grade_level}] {q.title} ({n_q} questions)")

    except Exception as e:
        db.rollback()
        print(f"Error seeding curriculum: {e}")
        import traceback
        traceback.print_exc()
        raise e
    finally:
        db.close()

if __name__ == "__main__":
    seed_curriculum()
