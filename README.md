# Mini CRM - Lead Management with AI Assist

A focused full-stack take-home project for managing sales leads. It pairs a Django REST API with a React interface and provides a server-side AI insight that summarizes lead notes and recommends one next step.

## Features

- Token-authenticated lead CRUD, validation, search, filters, and created-date sorting.
- Responsive React screens for login, list, create, edit, and details.
- AI insight endpoint: `POST /api/leads/:id/ai-summary/`; mock mode works with no key.
- Basic backend tests and seeded demo data.

## Stack and architecture

- Backend: Django, Django REST Framework, SQLite, token authentication.
- Frontend: React + Vite, React Router, a centralized REST client.
- AI: `leads/services/ai_service.py` is an isolated provider boundary. Django invokes it; the browser never receives an API key.

```
backend/       Django project, API, model, tests, AI service
frontend/      React pages, reusable form/table components, API client
```

## Run locally

Backend (Python 3.11+):

```bash
cd backend
python -m venv .venv
.venv\\Scripts\\activate                 # Windows PowerShell
pip install -r requirements.txt
copy .env.example .env                     # optional; defaults are development-safe
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

Frontend (Node 20+):

```bash
cd frontend
copy .env.example .env
npm install
npm run dev
```

Open `http://localhost:5173`. Test credentials: `demo` / `demo12345`.

## API

All lead routes require `Authorization: Token <token>`.

| Method | Endpoint | Purpose |
| --- | --- | --- |
| POST | `/api/auth/login/` | Get token using `username`, `password` |
| GET, POST | `/api/leads/` | List/create leads |
| GET, PATCH, PUT, DELETE | `/api/leads/:id/` | Retrieve/update/delete |
| POST | `/api/leads/:id/ai-summary/` | Create AI summary and next step |

List parameters: `search`, `status`, `source`, and `ordering=-created_at` (or `created_at`). Example: `/api/leads/?status=qualified&ordering=-created_at`.

Login example:

```json
POST /api/auth/login/
{ "username": "demo", "password": "demo12345" }
```

## AI configuration

Mock AI is default (`AI_MOCK_MODE=True`) and produces deterministic, useful output from notes. To use OpenAI, set:

```env
AI_MOCK_MODE=False
AI_PROVIDER=openai
OPENAI_API_KEY=your-key
```

The service requests JSON with `summary` and `next_action`. Empty notes return a helpful 400 response. Missing configuration or provider failures return a safe 503 message, without exposing internal credentials or errors.

## Deploy to Render

The repository includes `render.yaml`, which creates a Django API web service and PostgreSQL database. Push the repository to GitHub, then in Render select **New > Blueprint**, choose the repository, and apply the blueprint. Render provisions PostgreSQL, runs migrations, seeds the demo user, and exposes the API at an `onrender.com` URL.

Then create a Render **Static Site** from the same repository:

- Root directory: `frontend`
- Build command: `npm install && npm run build`
- Publish directory: `dist`
- Environment variable: `VITE_API_BASE_URL=https://YOUR-API.onrender.com/api`

After the static site is created, add its Render URL to the API service environment variable `ALLOWED_ORIGINS`, then redeploy the API. The included `_redirects` file supports React client-side routes. PostgreSQL is used in production because the Render web-service filesystem is ephemeral.

## Validation and security

Django validates required names, email syntax, and model-choice status/source values. DRF returns structured JSON validation errors. API access is protected by token authentication. CORS is limited to the configured local frontend origin; set `ALLOWED_ORIGINS` to a comma-separated allowlist for another origin. Never commit `.env` files.

## Tests

```bash
cd backend
python manage.py test
```

## Assumptions and trade-offs

- SQLite and a simple token login keep local setup intentionally small.
- Source values are constrained to the three examples in the brief; additional sources require an explicit model choice/migration.
- The mock provider is the default so the application is reviewable without paid credentials.
- CORS middleware is deliberately minimal for a local take-home application.

With more time, I would add pagination, a small status dashboard, stronger password/login UX, request throttling, a richer AI audit trail, and frontend component tests.

## Interview explanation

The backend owns data integrity, authentication, filtering, and external AI calls. The React client stays thin: pages compose reusable components and one API service handles authorization and errors. The AI service is independent of views, so changing provider does not affect the API contract or frontend. This keeps the core CRM dependable while treating AI as a bounded value-add.
