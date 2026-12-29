# App

AI Study/Tutor


# Problem

Students attending classes in college or even high school don’t always have the opportunity to reach out to their professors/teachers for help on homeworks or studying for an exam. In addition, plain lecture notes and materials aren’t substantial in understanding the material covered in class. Finally, students who don’t know effective study strategies can be hindered without any assistance or direction on how to study course material.


# Solution

An AI-powered study app that turns lecture notes into active practice. Students upload a lecture and review it at their own pace. Halfway through and again at the end, the app quizzes them on the pages they just covered. Questions they miss come back over the following days. Students can also ask questions and get answers that cite the page.


# Data Relations

Utilize pgvector inside Postgres to store both relations and vector data
Tables will be:
`users(id, name, email)`
`Notebook (id, name, created_at, color, user_id)`
`Sources(id, notebook_id, name, file_type, status, error, created_at, file_key, page_count)`
`Chunks(id, source_id, chunk_index, page_number, content, embeddings)`
`Quizzes(id, source_id, name, created_at, start_page, end_page)`
`Questions(id, quiz_id, chunk_id, question, answer, options)`
`Attempts(id, question_id, user_id, is_correct, answered_at)`
`Page_Views(user_id, source_id, page_number, viewed_at)`


# Scenarios
If a user uploads a PDF with no text, then the application could return and fail to upload the PDF because of the reason.

If the application or WiFi goes out mid-upload of a PDF document, then it will delete any progress made during the upload and ask the user to re-upload.

If a user asks a question outside of the documents, then the application would return that the question is outside of context.


# Tech Stack
Frontend
React
TypeScript
Vite

Backend
Python
FastAPI

Database
Postgres
Neon
pgvector (for vector storage)

Deployment
GitHub
Vercel
Docker


