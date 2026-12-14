# Mobile student API

All routes use the `/api/v1` prefix. Authenticated routes require `Authorization: Bearer <access_token>`. Responses use the existing `{ "success": true, "data": ... }` envelope.

## Exams

- `GET /exams?page=1&page_size=50` lists published exams available to the signed-in student. Course-specific exams are visible to enrolled students only.
- `GET /exams/{quiz_id}` returns exam metadata and public question fields. Correct answers are never included before submission.
- `POST /exams/{quiz_id}/attempts` starts an attempt and returns its ID and questions.
- `POST /exams/attempts/{attempt_id}/submit` accepts `{ "answers": { "<question_id>": "<answer>" }, "time_spent_seconds": 90 }` and returns the result/review. Attempts belong to the current student and cannot be submitted twice.
- `GET /exams/results` lists the current student's completed attempts.
- `GET /exams/attempts/{attempt_id}/result` returns the current student's attempt and, if completed, any review fields permitted by the quiz.

Exam routes are student-only. Published exam questions and course enrollment are checked server-side.

## AI tutor

- `POST /ai/tutor/chat` accepts `{ "message": "Explain fractions", "subject": "Mathematics" }` and returns a tutor response.
- `GET /ai/tutor/history` returns the signed-in user's tutor messages.
- `DELETE /ai/tutor/history` clears that user's conversation.

The tutor API uses the existing in-process `ai.tutor` service. Its built-in response generator is not a hosted LLM integration, and conversation history is held in process memory.
