# Career Compass

A full-stack, explainable career guidance app. React, TypeScript, Tailwind, Recharts and Lucide power the responsive interface. Django REST Framework and PostgreSQL provide the API. Career matching uses scikit-learn TF-IDF and cosine similarity, with preprocessing, feature extraction, similarity, recommendation, skill gap and roadmap code separated for later model upgrades.

## Features

- Registration, login, logout, session cookies, CSRF, profile editing and password reset.
- Four-step saved assessment for education, experience, skills, interests, goals and learning style.
- TF-IDF career recommendations with overlap explanations, skill gaps, technologies, responsibilities and growth paths. The percentage is text similarity, never a hiring probability.
- Searchable career directory, saved and recently viewed careers, assessment history and dashboard.
- Skill gap detail and phased roadmap with resources, exercises, project prompts and persistent checkboxes.
- Resume skill extraction for PDF, DOCX and TXT. Files are parsed in memory and discarded.
- Dataset-grounded career assistant and a directional readiness score with its formula.
- Light/dark themes, responsive screens, loading, empty and error states.

## Windows setup

Install Python 3.12, Node.js 20 or newer, and Git. PostgreSQL is optional for local development; SQLite is used by default.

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
npm install
npm run dev
```

Open `http://localhost:5173`. The API is at `http://127.0.0.1:8000/api`. Create an account in the UI. To use PostgreSQL locally, set `DATABASE_URL` in `.env` to a PostgreSQL URL and ensure the database exists. Django reads environment variables from the process; PowerShell example: `$env:DATABASE_URL='postgresql://user:password@localhost:5432/career_compass'`.

## Run tests and checks

```powershell
python manage.py check
python manage.py test guidance
npm run build
```

Tests cover directory access, registration/session, recommendation ranking and resume authentication. Before opening a browser, confirm both the API and Vite terminal report ready. The seed command is safe to run repeatedly.

## API docs

See [API.md](API.md). The API uses session authentication. The frontend calls `/api/csrf/` and then sends `X-CSRFToken` on writes.

## Render deployment

`render.yaml` defines a static site, Django web service and PostgreSQL database. Push this repository to GitHub, then in Render choose **New → Blueprint**, connect the repository and deploy the Blueprint. The service build installs requirements, collects static files, runs migrations and seeds careers. Set the Blueprint's `sync: false` values when prompted:

1. `VITE_API_URL`: `https://<your-api-service>.onrender.com`
2. `FRONTEND_URL`: `https://<your-static-site>.onrender.com`
3. `CORS_ALLOWED_ORIGINS`: the same static site URL.
4. `CSRF_TRUSTED_ORIGINS`: the same static site URL.
5. `RESEND_API_KEY`: a Resend API key. Verify a sending domain with Resend and set `DEFAULT_FROM_EMAIL` to that verified sender before production use.

After first deployment, check the static site build has `VITE_API_URL` available during build and test login, assessment, password reset, and uploaded resume extraction. The frontend and API are separate origins, so use their full HTTPS origins in the Render variables. `DEBUG=False`, generated `SECRET_KEY`, hosts, database and rewrite rules are included in the Blueprint.

### Render free tier limits (checked 24 Dec 2026)

- Free web services sleep after 15 minutes with no inbound traffic and take about a minute to wake. Their filesystems are ephemeral; this app does not store resume files.
- Free Postgres is 1 GB and expires 30 days after creation. It becomes inaccessible on expiry and Render deletes it after a further 14-day upgrade grace period. Export data or upgrade before then.
- Free services can be restarted, have monthly included instance-hour and bandwidth/build limits, and are not intended for production reliability.
- Render blocks SMTP ports 25, 465 and 587 on free web services. Password reset uses Resend's HTTPS API on port 443. Without `RESEND_API_KEY`, local dev prints reset email content; production's disabled fallback does not send.

References: [Render free instances](https://render.com/docs/free), [Blueprint spec](https://render.com/docs/blueprint-spec), [Django deployment](https://render.com/docs/deploy-django), [Render outbound connection limits](https://render.com/docs/outbound-connections).

## Security and deployment notes

Use HTTPS in production, a verified mail sender, strong generated secrets, and paid Postgres for persistent production data. Django's password validators are enabled. Cookies are HTTP-only where applicable, CSRF middleware is active, CORS credentials are restricted to configured origins, and uploads are size-limited and not retained. The readiness metric is an orientation aid based on library-wide skill coverage (70%) and completed roadmap items (30%), not a hiring prediction.
