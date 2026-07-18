# TrainIQ AI — Enterprise Corporate Training & Onboarding Copilot

A multi-tenant AI platform that lets companies upload their training content
(SOPs, policy docs, onboarding manuals) and get:

- RAG-based Q&A — employees ask questions, get cited answers
- Auto Quiz Generation — content turned into assessments automatically
- Learning Path Agent — recommends next training module (Google ADK)
- Admin Analytics Dashboard — completion rate, weak topics, cost tracking

## Tech Stack

- FastAPI, PostgreSQL, Redis, Qdrant
- Google ADK (agent orchestration)
- Docker, Kubernetes (planned)

## Local Setup

\`\`\`bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
docker compose up -d
uvicorn app.main:app --reload
\`\`\`

## Status

🚧 Actively in development — Sprint 1 (Auth + RAG foundation)
