# Career Compass

Career Compass is a full-stack, explainable career guidance app for school students, diploma holders, graduates, professionals and career changers. It uses React, TypeScript, Tailwind CSS, Recharts and Lucide with Django REST Framework and PostgreSQL (SQLite is available for local development).

The catalogue contains 67 occupations across engineering, architecture, health, science, commerce, management, law and public service, design and media, education, agriculture and environment, hospitality, skilled trades, sport, entrepreneurship and computing. Occupation labels and codes are mapped from O*NET 31.1. India pathway notes are separately adapted and link to official authorities when identified. See [DATA_SOURCES.md](DATA_SOURCES.md) for attribution and limits.

## What it does

- Session registration, login/logout, CSRF protected writes, profile management and password reset through Resend's HTTPS API.
- A saved five-step assessment for education level and stream, interests, activities, strengths, skills in any field, work preferences, experience and goals. Users can answer in free text and receive a field-specific follow-up.
- Two-stage recommendation: shortlist fields from profile evidence, then compare roles with a fixed weighted fit score (skills 35%, interests 30%, education route alignment 20%, work preferences 15%). It shows evidence and missing skills. The weights are not renormalized when evidence is absent. Scores are guidance-fit scores, not hiring probabilities. Sparse profiles are asked for more information.
- Career details, searchable directory, skill-gap priorities, practice project suggestions, role roadmaps with saved progress, assessment history and dashboard.
- Dataset-grounded career assistant and PDF, DOCX or TXT resume skill extraction. Uploads are parsed in memory and discarded; extracted terms are added to the profile.
- Responsive light and dark UI, loading, empty and error states.

The occupation data is not a complete list of Indian careers. Role-specific eligibility, examinations, registration, licences and programme availability change and vary by state, institution and employer. Each exam is explicitly labelled as programme-specific; check linked authority notices before making an education or career decision. Some occupations, regions and pathways are not covered yet.

## Windows setup

Install Python 3.12, Node.js 20 or newer, and Git. PostgreSQL is optional locally; SQLite is used by default.

```powershell
cd C:\Users\YOURNAME\Desktop\Career-Guidance
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
python manage.py migrate
python manage.py seed_careers
python manage.py runserver
```

In a second PowerShell window:

```powershell
cd C:\Users\YOURNAME\Desktop\Career-Guidance
npm.cmd install
npm.cmd run dev
```

Open `http://localhost:5173`. Vite proxies `/api` to Django at `http://127.0.0.1:8000` in development. For local PostgreSQL, set `DATABASE_URL` in `.env` to a PostgreSQL URL after creating the database. `.env` is local only; do not commit secrets.

## Tests and checks

```powershell
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test guidance
npm.cmd run build
```

The Django tests exercise catalogue breadth, authentication, recommendations for nursing, commerce, law, design, mechanical, agriculture and IT profiles, an unclear profile, interest-led field changes, resume authentication, skill gaps and roadmap progress. Frontend production build should be run after `npm install`.

## Render

`render.yaml` defines a static frontend, one-worker Django service and PostgreSQL database. The React client uses same-origin `/api`; the static API rewrite is ordered before the React `/*` fallback. Follow [Render's Blueprint guide](https://render.com/docs/blueprint-spec) to connect the GitHub repository and create the Blueprint. Set the prompted values for `CORS_ALLOWED_ORIGINS`, `CSRF_TRUSTED_ORIGINS`, `FRONTEND_URL`, `RESEND_API_KEY` and `DEFAULT_FROM_EMAIL` using your deployed URLs and a verified sender. The API host in the static rewrite must match the actual Render API service name if you rename it.

Render free services can sleep after inactivity and cold starts can take around a minute. Render Free Postgres is 1 GB and expires 30 days after creation; it becomes inaccessible at expiry and is deleted after a further 14-day upgrade grace period. Free service filesystems are ephemeral and this app does not keep uploaded resumes there. Free tiers have monthly usage limits and are not production reliability guarantees. Check [current Render free instance limits](https://render.com/docs/free) before deployment.

## API

See [API.md](API.md). Authenticated browser calls use Django session cookies and `X-CSRFToken` from `GET /api/csrf/`.
