# 🎬 Movie Agent — Google ADK + Gradio

A simple conversational movie agent built with **Google ADK** and **Gradio**.  
Ask it anything about Fight Club, Inception, The Dark Knight, The Matrix, or Interstellar.

---

## Project Structure

```
movie_agent_ui/
├── app.py        ← Gradio UI + ADK session setup
├── agent.py      ← ADK agent definition
└── tools.py      ← get_movie_details tool (TMDB API)
```

---

## Prerequisites

- Python 3.10+
- A Google Gemini API key → https://aistudio.google.com
- A TMDB API key → https://www.themoviedb.org/settings/api

---

## Installation

```bash
pip install google-adk google-genai gradio python-dotenv requests
```

---

## Configuration

Create a `.env` file in the project folder:

```
GOOGLE_API_KEY=your-gemini-key
TMDB_API_KEY=your-tmdb-key
```

---

## Run

```bash
python app.py
```

Open **http://localhost:7860** in your browser.

---

## How It Works

```
User types message
       │
       ▼
chat() is called by Gradio
       │
       ▼
Message wrapped as Content(role="user", parts=[Part(text=message)])
       │
       ▼
runner.run() sends it to Gemini (gemini-2.5-flash)
       │
       ▼
Agent decides to call get_movie_details(movie_id)
       │
       ▼
Tool fetches data from TMDB API
       │
       ▼
Agent forms a reply using tool result
       │
       ▼
Final response returned to Gradio → shown in chat
```

---

## Key Concepts

| Concept | What it does |
|---|---|
| `InMemorySessionService` | Stores session data in RAM — lost on restart |
| `Session` | A single conversation thread identified by `SESSION_ID` |
| `Runner` | Connects the agent, session service, and handles event streaming |
| `get_movie_details` | Tool that fetches movie data from TMDB by movie ID |

---

## Supported Movies (built-in IDs)

| Movie | TMDB ID |
|---|---|
| Fight Club | 550 |
| Inception | 27205 |
| The Dark Knight | 155 |
| The Matrix | 603 |
| Interstellar | 157336 |

---

## Terminal Logs

When running, the terminal shows:

```
[USER]  Can you tell me about Fight Club?
[EVENT] author=tool_agent        | final=False
[EVENT] author=get_movie_details | final=False
[EVENT] author=tool_agent        | final=True
[AGENT] Fight Club is a drama and thriller...
```

- `author=tool_agent` → LLM is responding
- `author=get_movie_details` → tool was invoked
- `final=True` → reply is being sent back to user