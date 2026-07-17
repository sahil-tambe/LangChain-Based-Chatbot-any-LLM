# AI-Chatbot

Starter structure for a production-style AI chatbot using FastAPI and LangChain.

## Included

- FastAPI application entry point
- Environment-based configuration loader
- Placeholder modules for chatbot logic and prompts
- Frontend template and static asset structure

## Setup

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app:app --reload
```

## Health Check

Visit `http://127.0.0.1:8000/health` to confirm the app is running.
