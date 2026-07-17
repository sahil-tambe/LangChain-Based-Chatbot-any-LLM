"""FastAPI application entry point."""

from __future__ import annotations

import logging
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from chatbot import clear_session, generate_response

from config import settings

# Configure logging as soon as the app starts importing modules.
settings.configure_logging()
logger = logging.getLogger(__name__)

app = FastAPI(title=settings.app_name)
BASE_DIR = Path(__file__).resolve().parent
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")


class ChatRequest(BaseModel):
    """Request body for sending a chat message."""

    session_id: str
    message: str


class ClearRequest(BaseModel):
    """Request body for clearing one chat session."""

    session_id: str


@app.get("/")
async def home():
    """Render the main chat interface."""

    logger.info("Incoming request: GET /")
    return FileResponse(BASE_DIR / "templates" / "index.html")


@app.get("/health")
async def health_check() -> dict[str, str]:
    """Return application health information."""

    logger.info("Incoming request: GET /health")
    return {
        "status": "healthy",
        "model": settings.model_name,
        "version": "1.0.0",
    }


@app.post("/chat")
async def chat(request: ChatRequest) -> dict[str, str | bool]:
    """Send a message to the chatbot and return the reply."""

    logger.info("Incoming request: POST /chat")
    logger.info("Session ID: %s", request.session_id)

    session_id = request.session_id.strip()
    message = request.message.strip()

    if not session_id:
        logger.error("Chat request failed: empty session ID.")
        return JSONResponse(
            status_code=400,
            content={"success": False, "error": "Session ID cannot be empty."},
        )

    if not message:
        logger.error("Chat request failed: empty message. Session ID: %s", session_id)
        return JSONResponse(
            status_code=400,
            content={"success": False, "error": "Message cannot be empty."},
        )

    reply = generate_response(session_id, message)
    return {
        "success": True,
        "session_id": session_id,
        "reply": reply,
    }


@app.post("/clear")
async def clear(request: ClearRequest) -> dict[str, str | bool]:
    """Clear the stored conversation for one session."""

    logger.info("Incoming request: POST /clear")
    logger.info("Session ID: %s", request.session_id)

    session_id = request.session_id.strip()

    if not session_id:
        logger.error("Clear request failed: empty session ID.")
        return JSONResponse(
            status_code=400,
            content={"success": False, "error": "Session ID cannot be empty."},
        )

    clear_session(session_id)
    return {
        "success": True,
        "message": "Conversation cleared.",
    }
