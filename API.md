# API reference

Local base URL: `http://127.0.0.1:8000/api`; deployed frontend uses same-origin `/api`. JSON validation failures return a field-keyed object or `detail`.

Browser auth uses Django session cookies. Call `GET /csrf/` before writes and send its `csrfToken` value as `X-CSRFToken`.

| Method | Path | Auth | Purpose |
|---|---|---|---|
| GET | `/csrf/` | Public | Establish CSRF cookie and return token |
| POST | `/auth/register/` | Public | Register `{email,password,first_name}` |
| POST | `/auth/login/` | Public | Sign in `{email,password}` |
| POST | `/auth/logout/` | Session | End session |
| GET | `/auth/me/` | Optional | Current account and profile, or null user |
| POST | `/auth/password-reset/` | Public | Request `{email}`; generic response prevents account discovery |
| POST | `/auth/password-reset/confirm/` | Public | Confirm `{uid,token,password}` |
| PATCH | `/profile/` | Session | Update serialized profile fields |
| GET | `/careers/?q=&category=` | Public | Search/filter active occupation catalogue |
| GET | `/careers/{slug}/` | Public | Occupation detail; records a view when signed in |
| POST | `/assessments/` | Session | Start saved assessment |
| GET | `/assessments/` | Session | Assessment history |
| GET/PATCH | `/assessments/{id}/` | Session | Read or save answers and completion |
| GET | `/recommendations/` | Session | Top 5 weighted recommendations, field shortlist, follow-up questions and score note |
| GET | `/careers/{slug}/skill-gap/` | Session | Acquired, weak and missing skills, priority, resource and practice suggestion |
| GET | `/careers/{slug}/roadmap/` | Session | Career learning phases with saved checkbox state |
| PUT | `/roadmap/progress/` | Session | Save `{career,item_id,done}` |
| GET | `/saved/` | Session | List saved careers |
| POST/DELETE | `/saved/{slug}/` | Session | Save/remove career |
| GET | `/dashboard/` | Session | Profile, saved and recent careers, assessment history and readiness breakdown |
| POST | `/resume/` | Session | Upload PDF/DOCX/TXT, max 5 MB; extraction happens in memory |
| POST | `/assistant/` | Session | Ask `{question}`; returns dataset-grounded answer and matching careers |

## Recommendation response

The response is an object with `insufficient_information`, `message` (when needed), `shortlisted_fields`, `follow_up_questions`, `score_note` and `results`. Each result contains `career`, `score` (0–100), `label` (`Strong`, `Moderate` or `Exploratory`), `score_breakdown`, `reasons`, `matched_skills`, `missing_skills`, `shortlisted_field` and `education_gap_bands`.

Fixed component weights are skill match 35%, interest match 30%, education-route alignment 20%, work-preference match 15%. Missing evidence remains zero rather than causing other dimensions to grow. Education bands are coarse planning signals rather than admissions eligibility. Scores are not hiring probabilities. `insufficient_information: true` means the app returns questions instead of rankings.

## Assessment answer keys

`answers` is an extensible JSON object. Current keys include `education_level`, `education_stream`, `education`, `experience`, `interests`, `preferred_activities`, `strengths`, `technical_skills`, `soft_skills`, `skills_description`, `work_preferences`, `goals`, `learning_style`, `bio` and `followup`. List values can be arrays or delimited text; profile persistence stores normalized lists for the relevant profile fields.
