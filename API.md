# API reference

Base URL: `http://127.0.0.1:8000/api`. Browser requests use Django session cookies and CSRF tokens. Call `GET /csrf/` before mutating requests and send the returned token in `X-CSRFToken`. JSON errors use a `detail` or field keyed message.

| Method | Path | Auth | Purpose |
|---|---|---|---|
| GET | `/csrf/` | Public | Establish CSRF cookie and return token |
| POST | `/auth/register/` | Public | Register `{email,password,first_name}` |
| POST | `/auth/login/` | Public | Sign in `{email,password}` |
| POST | `/auth/logout/` | Session | End session |
| GET | `/auth/me/` | Session | Current account and profile |
| POST | `/auth/password-reset/` | Public | Request reset `{email}` (generic response) |
| POST | `/auth/password-reset/confirm/` | Public | Confirm `{uid,token,password}` |
| PATCH | `/profile/` | Session | Update profile fields |
| GET | `/careers/?q=&category=` | Public | Search/filter career dataset |
| GET | `/careers/{slug}/` | Public | Career details; records a view when signed in |
| POST | `/assessments/` | Session | Create a saved assessment |
| GET/PATCH | `/assessments/{id}/` | Session | Read/update answers and completion |
| GET | `/recommendations/?limit=5` | Session | Rank career matches with skill signals |
| GET | `/careers/{slug}/skill-gap/` | Session | Acquired and missing skills |
| GET | `/careers/{slug}/roadmap/` | Session | Learning phases and saved checkboxes |
| PUT | `/roadmap/progress/` | Session | Save `{career,item_id,done}` |
| GET | `/saved/` | Session | List saved careers |
| POST/DELETE | `/saved/{slug}/` | Session | Save or remove a career |
| GET | `/dashboard/` | Session | Profile, recent views, saved items and readiness breakdown |
| POST | `/resume/` | Session | Upload PDF/DOCX/TXT for in-memory extraction (max 5 MB) |
| POST | `/assistant/` | Session | Ask `{question}` against career dataset |

Recommendation scores are TF-IDF cosine similarity over profile and career text; they are not hiring probabilities. Resume uploads are parsed in memory and never written to Render's filesystem. Password reset sends through Resend's HTTPS API when configured; local development prints the reset message to the terminal.
