"""LangChain + Google Gemini chatbot integration.

This module keeps the chatbot integration intentionally small and focused.
It exposes a single public function, ``generate_response()``, which sends
one user message to Gemini and returns the model's text reply.
"""

from __future__ import annotations

import logging
import socket
import time

from google.api_core.exceptions import (
    GoogleAPICallError,
    PermissionDenied,
    ServiceUnavailable,
    Unauthenticated,
)
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.messages import AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_google_genai.chat_models import ChatGoogleGenerativeAIError

from config import settings
from prompts import get_chat_prompt

logger = logging.getLogger(__name__)
_llm: ChatGoogleGenerativeAI | None = None
_session_histories: dict[str, ChatMessageHistory] = {}

__all__ = ["generate_response", "clear_session"]


def _build_llm() -> ChatGoogleGenerativeAI:
    """Create and return the Gemini chat model client.

    Raises:
        ValueError: If the Google API key is missing.
    """

    if not settings.google_api_key:
        raise ValueError("GOOGLE_API_KEY is missing.")

    return ChatGoogleGenerativeAI(
        model=settings.model_name,
        temperature=settings.temperature,
        google_api_key=settings.google_api_key,
    )


def _get_llm() -> ChatGoogleGenerativeAI:
    """Return a cached Gemini client so it is not rebuilt every request."""

    global _llm

    if _llm is None:
        _llm = _build_llm()

    return _llm


def _get_session_history(session_id: str) -> ChatMessageHistory:
    """Return the chat history for a session, creating it if needed."""

    if session_id not in _session_histories:
        _session_histories[session_id] = ChatMessageHistory()
        logger.info("Created new chat session: %s", session_id)

    return _session_histories[session_id]


def _extract_text(response: AIMessage) -> str:
    """Extract plain text from a LangChain model response."""

    content = response.content

    if isinstance(content, str):
        return content.strip()

    if isinstance(content, list):
        parts: list[str] = []

        for item in content:
            if isinstance(item, str):
                parts.append(item)
                continue

            if isinstance(item, dict):
                text = item.get("text")
                if isinstance(text, str):
                    parts.append(text)

        return "\n".join(part.strip() for part in parts if part.strip())

    return str(content).strip()


def _friendly_error_message(error: Exception) -> str:
    """Convert internal exceptions into friendly user-facing messages."""

    if isinstance(error, ValueError):
        return "The chatbot is not configured yet. Please add a valid Google API key."

    if isinstance(error, (Unauthenticated, PermissionDenied)):
        return "Authentication with Google Gemini failed. Please verify the API key and try again."

    if isinstance(error, (ServiceUnavailable, TimeoutError, socket.gaierror, ConnectionError, OSError)):
        return "I could not reach Google Gemini right now. Please check your internet connection and try again."

    if isinstance(error, (GoogleAPICallError, ChatGoogleGenerativeAIError)):
        return "Google Gemini returned an error while processing your request. Please try again in a moment."

    return "Something went wrong while generating a response. Please try again."


def generate_response(session_id: str, message: str) -> str:
    """Send one message to Gemini and return the text response.

    Args:
        session_id: Unique session identifier for the conversation.
        message: The user's input message.

    Returns:
        The model's text response, or a friendly error message if something fails.
    """

    try:
        cleaned_session_id = session_id.strip()
        cleaned_message = message.strip()

        if not cleaned_session_id:
            logger.warning("Received an empty session ID.")
            return "Please provide a valid session ID."

        if not cleaned_message:
            logger.warning("Received an empty message.")
            return "Please enter a message before sending."

        # Reuse the same model client after the first successful setup.
        llm = _get_llm()
        prompt = get_chat_prompt()
        chain = prompt | llm
        session_history = _get_session_history(cleaned_session_id)
        logger.info("Sending request to Gemini model: %s", settings.model_name)

        # Measure request time so slow model calls are easy to spot in logs.
        start_time = time.perf_counter()
        response = chain.invoke(
            {
                "history": session_history.messages,
                "input": cleaned_message,
            }
        )
        duration = time.perf_counter() - start_time
        logger.info("Gemini response took %.2f seconds", duration)

        # Convert the LangChain response object into plain text for callers.
        text_response = _extract_text(response)

        if not text_response:
            logger.warning("Gemini returned an empty response.")
            return "I received an empty response from Gemini. Please try again."

        # Save the latest exchange so future messages can use prior context.
        session_history.add_user_message(cleaned_message)
        session_history.add_ai_message(text_response)

        return text_response

    except Exception as error:
        logger.exception("Failed to generate chatbot response: %s", error)
        return _friendly_error_message(error)


def clear_session(session_id: str) -> None:
    """Clear the stored conversation history for one session."""

    cleaned_session_id = session_id.strip()

    if not cleaned_session_id:
        logger.warning("Received an empty session ID for clearing history.")
        return

    if cleaned_session_id in _session_histories:
        del _session_histories[cleaned_session_id]
        logger.info("Cleared chat session: %s", cleaned_session_id)
