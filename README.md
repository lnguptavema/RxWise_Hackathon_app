# RxWise AI

RxWise AI is an AI-powered prescription intelligence platform designed for the NxtWave Idea2Impact 2026 AI Hackathon. It helps users understand prescription medicines, identify generic alternatives, and compare estimated prices.

## Tech stack

- Frontend: React, Vite, Tailwind CSS
- Backend: FastAPI, SQLAlchemy, SQLite
- AI: OCR + LLM-style normalization pipeline

## Running locally

### Frontend

```bash
cd frontend
npm install
npm run dev
```

### Backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

## Project structure

- frontend/src/components
- frontend/src/pages
- backend/api
- backend/routers
- backend/services
- backend/models
- backend/schemas
