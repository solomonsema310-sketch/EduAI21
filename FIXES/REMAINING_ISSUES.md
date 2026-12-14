# Historical Test Failures - Detailed Analysis

> Historical snapshot only. In the current checkout, these test files were placeholders and the failures below could not be reproduced as a suite. Current regression coverage and results are summarized in [README.md](README.md).

## API Tests Failures (2)

### 1. TestAuthEndpoints::test_register_invalid_email
**File:** `tests/test_api.py`
**Status:** ❌ FAILED
**Issue:** Registration validation expects HTTP 422 (Unprocessable Entity) but receives 400 (Bad Request)
**Root Cause:** Email validation happens at the request model level vs service level
**Fix:** Update email validation in auth_routes.py to return 422 instead of 400

### 2. TestAuthEndpoints::test_login_invalid_credentials
**File:** `tests/test_api.py`
**Status:** ❌ FAILED  
**Issue:** Login test receives empty response instead of error message
**Root Cause:** Possible issue with test setup or response encoding
**Fix:** Review test setup and auth_service error handling

---

## Service Tests Failures (25)

### CourseService (1 failure)

#### test_generate_unique_slug_with_counter
**File:** `tests/test_services.py::TestCourseService`
**Issue:** Slug generation with counter is not working correctly
**Expected:** Slug should have counter appended (e.g., "course-name-2")
**Actual:** Returns False
**Fix Needed:** Check `course_service.generate_unique_slug()` implementation

---

### ExamService (1 failure)

#### test_is_answer_correct_essay_with_overlap
**File:** `tests/test_services.py::TestExamService`
**Issue:** Essay answer checking with word overlap is not implemented correctly
**Expected:** Returns True for overlapping answers
**Actual:** Returns False
**Fix Needed:** Implement proper word overlap detection in essay grading

---

### AITutor (5 failures)

#### Missing Attributes/Methods
1. **test_ai_tutor_instantiation**
   - Missing attribute: `conversation_history`
   - Need to initialize in `__init__`

2. **test_tutor_conversation_history_tracking**
   - Missing method: `add_to_history()`
   - Should track conversation turns

3. **test_clear_conversation_history**
   - Missing method: `add_to_history()` and clear functionality

#### Wrong Method Signatures
4. **test_generate_response_returns_structure**
   - Error: `generate_response()` got unexpected keyword argument
   - Current method signature needs review

5. **test_grade_answer_***  (multiple_choice, true_false, short_answer, essay)
   - Error: `grade_answer()` got unexpected keyword argument 'quest...'
   - Method signature doesn't match test expectations
   - Tests pass: `question_id`, `student_answer`, `question_type`

**File:** `ai/tutor.py`
**Recommendation:** Review AITutor class implementation and align method signatures with tests

---

### QuestionGenerator (4 failures)

#### Missing Attributes
1. **test_question_generator_instantiation**
   - Missing attribute: `templates`
   - Should store question templates in `__init__`

#### Wrong Method Signatures
2. **test_generate_questions_returns_list**
   - Error: `generate_questions()` got unexpected keyword argument
   - Expected parameters: `topic`, `count`, `difficulty`

3. **test_generate_questions_structure**
   - Same method signature issue as above

4. **test_generate_quiz_returns_dict**
   - Error: `generate_quiz()` got unexpected keyword argument
   - Expected parameters: `topic`, `num_questions`, `difficulty`

**File:** `ai/question_generator.py`
**Recommendation:** Update method signatures to match test expectations

---

### LearningAnalytics (5 failures)

#### Missing Response Keys
1. **test_calculate_progress_no_enrollments**
   - Error: KeyError 'overall_percent'
   - Response missing required key

2. **test_calculate_progress_with_data**
   - Error: KeyError 'overall_percent'
   - Same as above

3. **test_calculate_engagement_no_data**
   - Error: KeyError 'level'
   - Response structure incorrect

#### Wrong Response Structure
4. **test_generate_student_report**
   - Error: 'overall_summary' key missing from response
   - Need to add report summary section

5. **test_generate_course_analytics**
   - Error: TypeError '>' not supported between 'MagicMock' and 'int'
   - Issue with mock object comparison in analytics calculation

**File:** `ai/analytics.py`
**Recommendation:** Update analytics calculations to include all required keys

---

### UserService (1 failure)

#### test_user_service_update_profile_safe_fields
**Issue:** Mock configuration problem with `return_value` attribute
**Error:** `'method' object has no attribute 'return_value'`
**Recommendation:** Review test mock setup for user_service

---

### Utils/Helpers (2 failures)

#### test_mask_email
**Current:** `'t**t@example.com'`
**Expected:** `'te**@e******.***'`
**Issue:** Email masking logic is incorrect
**Fix:** Need to mask more characters properly

#### test_mask_phone  
**Current:** `'+25*******567'`
**Expected:** `'+25191******67'`
**Issue:** Phone masking should keep more digits visible
**Fix:** Adjust masking pattern for phone numbers

**File:** `utils/helpers.py`

---

### Utils/Validators (1 failure)

#### test_validate_phone_ethiopian
**Current:** Returns `'+251911234567'`
**Expected:** Returns `'0911234567'`
**Issue:** Phone validation should normalize format or return original
**Fix:** Check phone validation logic and format standardization

**File:** `utils/validators.py`

---

## Summary by Category

| Category | Failures | Type |
|----------|----------|------|
| API | 2 | HTTP status codes, response format |
| CourseService | 1 | Business logic |
| ExamService | 1 | Business logic |
| AITutor | 5 | Missing attributes/methods, signatures |
| QuestionGenerator | 4 | Missing attributes, signatures |
| LearningAnalytics | 5 | Missing keys, type errors |
| UserService | 1 | Mock setup |
| Utils/Helpers | 2 | Logic errors |
| Utils/Validators | 1 | Format handling |

## Priority Fixes

### High Priority (Core Functionality)
1. AITutor class - 5 failures affecting AI features
2. QuestionGenerator - 4 failures affecting question generation

### Medium Priority (Analytics & Services)
3. LearningAnalytics - 5 failures affecting student analytics
4. CourseService/ExamService - 2 failures affecting core features

### Low Priority (Utilities)
5. Utils - 3 failures affecting helper functions

---

## Testing Framework Notes

- Tests use `MagicMock` for database objects
- Some tests check response structure, not actual database operations
- Several tests need proper mock configuration (return_value setup)
