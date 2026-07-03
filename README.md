# Gyanmitra — AI-Powered Gamified Learning Platform

A holistic-development web platform for pre-primary and primary school children,
with three age-based worlds and an AI voice chatbot guide for kids who can't
read yet.

| World | Age group | Difficulty tiers |
|---|---|---|
| 🌼 Sprout Meadow | 3–5 | Easy / Medium / Hard |
| 🌴 Jungle Explorers | 6–9 | Easy / Medium / Hard |
| 🚀 Galaxy Academy | 10–12 | Easy / Medium / Hard |

## What's included

- **Frontend** (`frontend/`) — plain HTML/CSS/JS single-page app: the world
  map, topic + difficulty picker, quiz engine, results/streak screen, a
  progress page, and a floating voice chatbot widget.
- **Backend** (`backend/`) — Python **FastAPI** app: serves the level/question
  content, checks answers, stores each child's progress in SQLite, and powers
  the AI tutor chat endpoint. It also serves the frontend, so the whole thing
  runs as one process.
- **Voice chatbot ("Miko")** — uses the browser's built-in Web Speech API
  (`SpeechRecognition` for the child's voice, `SpeechSynthesis` for Miko's
  spoken replies) so voice works immediately, with no extra service or cost.
  For the 3–5 world, questions and instructions are also read aloud
  automatically, since that age group can't read yet.
- **AI replies** — if you set an `ANTHROPIC_API_KEY`, Miko's chat replies are
  generated  with an age-appropriate system prompt (short sentences
  for the youngest group, encouraging hints instead of direct answers, kid-safe
  guardrails). Without a key, Miko still works using warm, canned encouragement
  — so the app runs out of the box.

## Run it locally

```bash
cd backend
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

# optional: enable real AI chat replies
cp .env.example .env            # then paste your ANTHROPIC_API_KEY into .env

uvicorn main:app --reload
```

Open **http://127.0.0.1:8000** — that's the whole site (frontend + API on one
server).

> The `.env` file isn't auto-loaded by `main.py` in this starter — either
> `export ANTHROPIC_API_KEY=sk-ant-...` in your shell before running uvicorn,
> or add `from dotenv import load_dotenv; load_dotenv()` near the top of
> `main.py` (the package is already in `requirements.txt`).

## How the pieces fit together

```
frontend/index.html  →  loaded by the browser
        ↓ fetch()
backend/main.py       →  FastAPI routes:
    GET  /api/worlds                     world list for the map
    GET  /api/worlds/{id}                one world + its topics
    GET  /api/questions/{topic}/{diff}   question set (answers stripped)
    POST /api/check-answer               validates an answer, returns points
    POST /api/progress                   saves a completed activity
    GET  /api/progress/{student}         a child's history + total stars
    POST /api/chat                       Miko's AI reply (fallback)
backend/content.py     →  all level/topic/question data lives here
backend/progress.db    →  created automatically (SQLite) on first run
```

## Extending it

- **Add more questions**: everything lives in `backend/content.py` in a
  simple, consistent dict shape — add entries to `QUESTIONS` and they appear
  in the app automatically.
- **Add a new world/level**: add an entry to `WORLDS` in `content.py` with its
  own `topics` list, then add matching entries to `QUESTIONS`.
- **Accounts/auth**: progress is currently keyed by a typed-in name (no
  login) to keep the demo frictionless for young kids. For a real deployment,
  swap this for parent/teacher accounts and per-child profiles.
- **Real hosted voice AI**: the current voice loop (browser STT → text to
  `/api/chat` → fallback text → browser TTS) is free and fast. If you
  want a more expressive AI voice, swap the `speak()` function in `app.js` for
  a call to a text-to-speech API (e.g. ElevenLabs) instead of
  `SpeechSynthesisUtterance`.
- **Parent/teacher dashboard**: `/api/progress/{student}` already returns full
  history — a dashboard page summarizing multiple children is a natural next
  screen.
- **Deployment**: any host that runs a Python ASGI app works (Render,
  Railway, Fly.io, a VPS with `uvicorn`/`gunicorn`). Since the backend also
  serves the frontend, there's just one service to deploy.

## Design notes

Each world has its own color identity (meadow greens/yellows, jungle
teal/orange, galaxy indigo/violet) so a child can recognize "their" level at a
glance, and the landing page's dotted path visually ties the three worlds
together as one growing journey rather than three disconnected apps.
