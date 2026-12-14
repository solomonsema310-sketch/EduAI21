# -*- coding: utf-8 -*-
"""Aggregator exporting all 13 Ethiopian Curriculum 60-Question Subject Exams."""

from exam_banks.amharic_exam import AMHARIC_60_EXAM
from exam_banks.biology_exam import BIOLOGY_60_EXAM
from exam_banks.chemistry_exam import CHEMISTRY_60_EXAM
from exam_banks.citizenship_exam import CITIZENSHIP_60_EXAM
from exam_banks.economics_exam import ECONOMICS_60_EXAM
from exam_banks.english_exam import ENGLISH_60_EXAM
from exam_banks.general_science_exam import GENERAL_SCIENCE_60_EXAM
from exam_banks.geography_exam import GEOGRAPHY_60_EXAM
from exam_banks.history_exam import HISTORY_60_EXAM
from exam_banks.it_exam import IT_60_EXAM
from exam_banks.math_exam import MATH_60_EXAM
from exam_banks.physics_exam import PHYSICS_60_EXAM
from exam_banks.social_studies_exam import SOCIAL_STUDIES_60_EXAM

COMPREHENSIVE_60_EXAMS = [
    MATH_60_EXAM,
    PHYSICS_60_EXAM,
    CHEMISTRY_60_EXAM,
    BIOLOGY_60_EXAM,
    ENGLISH_60_EXAM,
    AMHARIC_60_EXAM,
    HISTORY_60_EXAM,
    GEOGRAPHY_60_EXAM,
    ECONOMICS_60_EXAM,
    IT_60_EXAM,
    GENERAL_SCIENCE_60_EXAM,
    SOCIAL_STUDIES_60_EXAM,
    CITIZENSHIP_60_EXAM,
]
