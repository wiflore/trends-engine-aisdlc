# Trends Engine (scaffold)

Minimal scaffold for the Trends Engine prototype (FastAPI backend + React + Vite frontend).

Getting started (development)

1. Backend (Python)

  - Create a virtualenv and install dependencies:

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r backend/requirements.txt

  - Run the backend server:

    uvicorn app.main:app --reload --port 8000

  - Health endpoint: http://localhost:8000/api/health

2. Frontend (JS + Vite)

  - From `frontend/` install dependencies and run dev server:

    cd frontend
    npm install
    npm run dev

  - Open http://localhost:5173 to view the frontend (it calls backend health endpoint).

3. Docker compose (local)

  - Start services:

    docker-compose up --build

Notes
- This scaffold is intentionally minimal. See `design.md`, `requirment.md`, and `task.md` for next tasks and design decisions.
