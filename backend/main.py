"""
Gyanmitra backend
------------------
FastAPI app that serves:
  - the level/world/topic/question content
  - a student progress store (SQLite)
  - an AI tutor chat endpoint (uses the Anthropic API if ANTHROPIC_API_KEY is
    set; otherwise falls back to warm, canned encouragement so the demo still
    works with zero configuration)
  - the static frontend (index.html / style.css / app.js)

Run with:
    pip install -r requirements.txt
    uvicorn main:app --reload
Then open http://127.0.0.1:8000
"""



import os
import sqlite3
import time
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

from fastapi import FastAPI
from dotenv import load_dotenv

load_dotenv()

import content

# --------------------------------------------------------------------------
# Setup
# --------------------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
FRONTEND_DIR = BASE_DIR.parent / "frontend"
DB_PATH = BASE_DIR / "progress.db"

app = FastAPI(title="Gyanmitra API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS progress (
            student_name TEXT NOT NULL,
            world_id TEXT NOT NULL,
            topic TEXT NOT NULL,
            difficulty TEXT NOT NULL,
            score INTEGER NOT NULL,
            total INTEGER NOT NULL,
            points INTEGER NOT NULL,
            completed_at INTEGER NOT NULL
        )
        """
    )
    return conn


# --------------------------------------------------------------------------
# Content endpoints
# --------------------------------------------------------------------------

@app.get("/api/worlds")
def list_worlds():
    """Return the three worlds (levels) with their age group and topics."""
    return list(content.WORLDS.values())


@app.get("/api/worlds/{world_id}")
def get_world(world_id: str):
    world = content.get_world(world_id)
    if not world:
        raise HTTPException(status_code=404, detail="World not found")
    topics = [{"id": t, "label": content.TOPIC_LABELS.get(t, t)} for t in world["topics"]]
    return {**world, "topics_detail": topics}


@app.get("/api/questions/{topic}/{difficulty}")
def get_questions(topic: str, difficulty: str):
    if difficulty not in ("easy", "medium", "hard"):
        raise HTTPException(status_code=400, detail="difficulty must be easy, medium or hard")
    questions = content.get_questions(topic, difficulty)
    if not questions:
        raise HTTPException(status_code=404, detail="No questions found for that topic/difficulty")
    # Strip the "answer" field before sending to the client, then expose a
    # separate check endpoint — keeps a minimal amount of honesty in the game.
    safe = [{k: v for k, v in q.items() if k != "answer"} for q in questions]
    return safe


class AnswerCheck(BaseModel):
    question_id: str
    topic: str
    difficulty: str
    selected_index: int


@app.post("/api/check-answer")
def check_answer(payload: AnswerCheck):
    questions = content.get_questions(payload.topic, payload.difficulty)
    q = next((q for q in questions if q["id"] == payload.question_id), None)
    if not q:
        raise HTTPException(status_code=404, detail="Question not found")
    correct = payload.selected_index == q["answer"]
    return {
        "correct": correct,
        "correct_index": q["answer"],
        "points": q["points"] if correct else 0,
    }


# --------------------------------------------------------------------------
# Progress endpoints
# --------------------------------------------------------------------------

class ProgressIn(BaseModel):
    student_name: str
    world_id: str
    topic: str
    difficulty: str
    score: int
    total: int
    points: int


@app.post("/api/progress")
def save_progress(p: ProgressIn):
    conn = get_db()
    conn.execute(
        "INSERT INTO progress (student_name, world_id, topic, difficulty, score, total, points, completed_at)"
        " VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        (p.student_name, p.world_id, p.topic, p.difficulty, p.score, p.total, p.points, int(time.time())),
    )
    conn.commit()
    conn.close()
    return {"status": "saved"}


@app.get("/api/progress/{student_name}")
def get_progress(student_name: str):
    conn = get_db()
    rows = conn.execute(
        "SELECT world_id, topic, difficulty, score, total, points, completed_at"
        " FROM progress WHERE student_name = ? ORDER BY completed_at DESC",
        (student_name,),
    ).fetchall()
    conn.close()
    history = [
        {
            "world_id": r[0], "topic": r[1], "difficulty": r[2],
            "score": r[3], "total": r[4], "points": r[5], "completed_at": r[6],
        }
        for r in rows
    ]
    total_points = sum(h["points"] for h in history)
    return {"student_name": student_name, "total_points": total_points, "history": history}


# --------------------------------------------------------------------------
# AI tutor chat endpoint
# --------------------------------------------------------------------------

class ChatIn(BaseModel):
    message: str
    age_group: str = "6-9"       # "3-5" | "6-9" | "10-12"
    world_name: Optional[str] = None
    topic: Optional[str] = None


FALLBACK_REPLIES = [
    "That's a great question! Let's think about it together, step by step.",
    "You're doing wonderfully! Try looking at the picture clues on screen.",
    "Hmm, let's break that into smaller pieces. What do you notice first?",
    "I believe in you! Take your time, there's no rush at all.",
    "Good thinking! Want a small hint, or do you want to try once more first?",
]


def build_system_prompt(age_group: str, world_name: Optional[str], topic: Optional[str]) -> str:
    if age_group == "3-5":
        style = (
            "The learner is 3-5 years old and may not be able to read yet. "
            "Use extremely short sentences (under 8 words), simple everyday words, "
            "lots of warmth and playful sounds. Never use abstract vocabulary. "
            "Always sound like a gentle, cheerful friend, never a teacher lecturing."
        )
    elif age_group == "6-9":
        style = (
            "The learner is 6-9 years old and is learning to read independently. "
            "Use short, clear sentences and simple vocabulary. Be encouraging, "
            "playful, and give hints rather than direct answers so they think for themselves."
        )
    else:
        style = (
            "The learner is 10-12 years old. Use clear, respectful language, a bit "
            "more detail is fine, but stay concise, warm, and encouraging. Nudge them "
            "toward reasoning it out themselves rather than just handing over the answer."
        )
    context = ""
    if world_name:
        context += f" They are currently exploring the '{world_name}' world."
    if topic:
        context += f" The current topic is '{topic}'."
    return (
        "You are Miko, a kind and encouraging learning buddy inside a children's "
        "educational app called Gyanmitra, for holistic development (academics, "
        "emotional wellbeing, and life skills) of pre-primary and primary school "
        "children. " + style + context +
        " Never discuss anything unsafe, scary, violent, or inappropriate for a "
        "child. If asked something off-topic or unsafe, gently steer back to "
        "learning and play. Keep every reply short enough to be read aloud in a "
        "few seconds. Do not use markdown formatting."
    )


@app.post("/api/chat")
def chat(payload: ChatIn):
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    system_prompt = build_system_prompt(payload.age_group, payload.world_name, payload.topic)

    if not api_key:
        # Zero-config fallback so the demo works without any API key.
        import random
        return {"reply": random.choice(FALLBACK_REPLIES), "source": "fallback"}

    try:
        import anthropic
        client = anthropic.Anthropic(api_key=api_key)
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=200,
            system=system_prompt,
            messages=[{"role": "user", "content": payload.message}],
        )
        reply_text = "".join(
            block.text for block in response.content if block.type == "text"
        ).strip()
        return {"reply": reply_text or "I'm here! Can you say that again?", "source": "ai"}
    except Exception as exc:  # pragma: no cover - defensive fallback
        import random
        return {"reply": random.choice(FALLBACK_REPLIES), "source": "fallback", "error": str(exc)}


# --------------------------------------------------------------------------
# Serve frontend
# --------------------------------------------------------------------------

@app.get("/")
def serve_index():
    return FileResponse(FRONTEND_DIR / "index.html")


app.mount("/", StaticFiles(directory=str(FRONTEND_DIR), html=True), name="frontend")
