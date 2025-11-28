# Upadhyai - AI Placement Preparation Platform

Upadhyai is a comprehensive, privacy-focused, on-premise SaaS platform for student placement preparation. It uses a multi-agent AI architecture to guide students through resume building, skill gap analysis, interview prep, and job matching.

## Features
- **Multi-Agent AI**: Specialized agents for Resume, Job Matching, Interviews, and RAG (Document Search).
- **Student Dashboard**: Track readiness, view tasks, and manage profile.
- **Admin Dashboard**: Analytics, Job Management, and Student Oversight.
- **Privacy First**: Designed to run locally with Ollama.

## Prerequisites
- Python 3.11+
- Node.js 18+
- Docker & Docker Compose (Optional but recommended for DB/Redis)
- PostgreSQL (if not using Docker)
- Ollama (running locally)

## Setup Instructions

### 1. Backend Setup
```bash
cd backend
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
python run.py
```
The API will be available at `http://localhost:8000`.

### 2. Frontend Setup
```bash
cd frontend
npm install
npm run dev
```
The UI will be available at `http://localhost:3000`.

### 3. AI Setup
Ensure Ollama is running:
```bash
ollama serve
ollama pull llama3
```

## Architecture
- **Backend**: FastAPI, LangChain, SQLAlchemy, Pydantic.
- **Frontend**: Next.js, Tailwind CSS, ShadCN UI.
- **Database**: PostgreSQL with `pgvector`.
