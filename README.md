# LangChain-Based AI Chatbot using FastAPI and Google Gemini

A conversational AI chatbot built using **FastAPI**, **LangChain**, and **Google Gemini**. The application supports multi-turn conversations through session-based memory, allowing users to maintain context across messages. It also provides a clean web interface and REST APIs for interacting with the chatbot.

This project demonstrates the integration of modern AI frameworks with a lightweight backend architecture. It was designed to showcase prompt engineering, conversation memory, API development, and LLM integration in a simple, modular, and beginner-friendly way.

---

# Features

- 🤖 Google Gemini LLM Integration
- 🔗 LangChain Prompt Chaining (LCEL)
- 💬 Session-based Conversation Memory
- 🔄 Multi-turn Conversations
- 🚀 FastAPI REST API
- 🧹 Clear Conversation Endpoint
- ⚠️ Error Handling
- 📝 Structured Logging
- 🌐 Responsive Web Interface

---

# Tech Stack

| Category | Technologies |
|----------|--------------|
| Backend | Python, FastAPI |
| AI Framework | LangChain |
| LLM | Google Gemini |
| Validation | Pydantic |
| Frontend | HTML, CSS, JavaScript |
| Configuration | python-dotenv |

---

# Project Structure

```text
AI-Chatbot/
│
├── app.py
├── chatbot.py
├── config.py
├── prompts.py
├── requirements.txt
├── .env.example
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
└── README.md
```

### File Description

- **app.py** – FastAPI application and API routes
- **chatbot.py** – LangChain, Gemini integration, and conversation logic
- **config.py** – Environment variable configuration
- **prompts.py** – Prompt template definitions
- **templates/index.html** – Web interface
- **static/style.css** – Application styling
- **static/script.js** – Frontend interaction logic

---

# Architecture

## Request Flow

```text
Browser
   │
   ▼
FastAPI
   │
   ▼
/chat Endpoint
   │
   ▼
LangChain Prompt
   │
   ▼
Conversation Memory
   │
   ▼
Google Gemini
   │
   ▼
AI Response
   │
   ▼
Browser
```

## Mermaid Diagram

```mermaid
flowchart TD

A[Browser]
B[FastAPI]
C[/chat Endpoint]
D[LangChain Prompt]
E[Conversation Memory]
F[Google Gemini]
G[Response]

A --> B
B --> C
C --> D
D --> E
E --> F
F --> G
G --> A
```

---

# Installation

## Clone Repository

```bash
git clone <repository-url>
```

## Create Virtual Environment

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

### macOS/Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Create .env

```env
GOOGLE_API_KEY=YOUR_API_KEY
MODEL_NAME=gemini-3.5-flash
TEMPERATURE=0.4
```

## Run Application

```bash
uvicorn app:app --reload
```

Open:

```
http://127.0.0.1:8000
```

Swagger API Documentation:

```
http://127.0.0.1:8000/docs
```

---

# Environment Variables

| Variable | Description | Example |
|-----------|-------------|---------|
| GOOGLE_API_KEY | Gemini API Key | AIza... |
| MODEL_NAME | Gemini model | gemini-3.5-flash |
| TEMPERATURE | Model creativity | 0.4 |

---

# API Documentation

## GET /health

Returns application status.

### Response

```json
{
  "status": "healthy",
  "model": "gemini-3.5-flash"
}
```

---

## POST /chat

### Request

```json
{
  "session_id": "sahil",
  "message": "Hello"
}
```

### Response

```json
{
  "success": true,
  "reply": "Hello! How can I help you today?"
}
```

---

## POST /clear

### Request

```json
{
  "session_id": "sahil"
}
```

### Response

```json
{
  "success": true,
  "message": "Conversation cleared."
}
```

---

# Sample Conversation

**User**

>Hello

**Assistant**

>Hello! How can I help you today?

---

**User**

>My favorite language is Python.

---

**User**

>What is my favorite language?

---

**Assistant**

>Your favorite language is Python.

---

# Error Handling

The application handles common runtime issues such as:

- Missing API Key
- Invalid Gemini Model
- Network Connectivity Issues
- Empty User Messages
- Unexpected Exceptions

Meaningful error responses are returned without exposing sensitive information.

---

# Future Improvements

Possible production enhancements include:

- Redis for persistent conversation memory
- User Authentication
- Database-backed chat history
- Streaming AI responses
- Docker deployment
- Automated unit and integration tests

---

# License

This project is licensed under the MIT License.
