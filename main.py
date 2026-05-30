"""
vesper-manor-api — FastAPI backend for Vesper Manor
Handles: connection tokens, Napster Function callbacks, writer state.
Deploy to Railway as vesper-manor-api.
"""

import os
import json
import requests
from pathlib import Path
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from dotenv import load_dotenv

from exorcise import exorcise_prose
from tarot import draw_tarot
from ghosts import get_newly_unlocked, get_next_ghost

load_dotenv()

app = FastAPI(title="Vesper Manor API", version="0.1.0")

# --- CORS ---
ALLOWED_ORIGINS = os.getenv("ALLOWED_ORIGINS", "http://localhost:5173").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Config ---
NAPSTER_API_KEY = os.getenv("NAPSTER_API_KEY")
NAPSTER_BASE_URL = "https://companion-api.napster.com"
AGENT_ID = os.getenv("NAPSTER_AGENT_ID", "01def8aa-56ff-41d0-93eb-7bbc167ff16e")
WRITER_ID = os.getenv("WRITER_ID", "wr_3caf9eb5ec75cfecc8cfb540ce4f")

# --- Writer state (JSON file, no DB for v1) ---
STATE_FILE = Path(__file__).parent / "writer_state.json"

def load_state() -> dict:
    if STATE_FILE.exists():
        return json.loads(STATE_FILE.read_text())
    return {
        "writer_id": WRITER_ID,
        "monster_method_phase": 0,
        "session_count": 0,
        "unlock_points": 0,
        "ghosts_unlocked": [],
        "tarot_history": [],
        "notes": [],
    }

def save_state(state: dict):
    STATE_FILE.write_text(json.dumps(state, indent=2))


# ---------------------------------------------------------------------------
# HEALTH
# ---------------------------------------------------------------------------
@app.get("/health")
def health():
    return {"status": "ok", "service": "vesper-manor-api"}


# ---------------------------------------------------------------------------
# TOKEN — replaces token_server.py; called by the React frontend
# ---------------------------------------------------------------------------
@app.get("/token")
def get_token():
    if not NAPSTER_API_KEY:
        raise HTTPException(status_code=500, detail="NAPSTER_API_KEY not configured")

    resp = requests.post(
        f"{NAPSTER_BASE_URL}/public/agents/{AGENT_ID}/connections",
        headers={"X-Api-Key": NAPSTER_API_KEY, "Content-Type": "application/json"},
        json={
            "channelType": "webrtc",
            "externalClientId": WRITER_ID,
            "disableIdleTimeout": True,
        },
        timeout=15,
    )

    if not resp.ok:
        raise HTTPException(status_code=502, detail=f"Napster error: {resp.text}")

    data = resp.json()
    if "token" not in data:
        raise HTTPException(status_code=502, detail=f"No token in Napster response: {data}")

    return {"token": data["token"]}


# ---------------------------------------------------------------------------
# NAPSTER FUNCTIONS
# Napster POSTs to these endpoints when Vesper calls a function.
# Payload shape TBD from Napster docs — handling generically for now.
# ---------------------------------------------------------------------------

@app.post("/functions/exorcise")
async def function_exorcise(request: Request):
    """
    Vesper calls this when the writer submits text for prose exorcism.
    Expected: { "text": "the prose to analyze" } somewhere in the payload.
    """
    body = await request.json()

    # Napster may nest args differently — try a few paths
    text = (
        body.get("text")
        or body.get("arguments", {}).get("text")
        or body.get("params", {}).get("text")
        or ""
    )

    if not text:
        return {"result": "No text provided. Send the prose you want exorcised."}

    result = exorcise_prose(text)
    return {"result": result.to_dict()}


@app.post("/functions/draw_tarot")
async def function_draw_tarot(request: Request):
    """
    Vesper calls this to draw a tarot card.
    Optionally accepts { "exclude": ["The Tower", ...] } to avoid repeats in a session.
    """
    body = await request.json()
    exclude = (
        body.get("exclude")
        or body.get("arguments", {}).get("exclude")
        or []
    )

    # Log to writer state
    state = load_state()
    card = draw_tarot(exclude=exclude)
    state["tarot_history"].append(card["card"])
    save_state(state)

    return {"result": card}


@app.post("/functions/record_progress")
async def function_record_progress(request: Request):
    """
    Vesper calls this when the writer completes a Monster Method beat or session goal.
    Expected: { "phase": int, "note": str, "points": int }

    Returns all newly-crossed ghost thresholds (may be multiple if points jump is large).
    """
    body = await request.json()
    args = body.get("arguments", body)  # Napster may wrap in arguments

    state = load_state()

    phase = args.get("phase")
    note = args.get("note", "")
    points = int(args.get("points", 1))

    if phase is not None:
        state["monster_method_phase"] = max(state["monster_method_phase"], phase)

    points_before = state["unlock_points"]
    state["unlock_points"] += points
    state["session_count"] += 1

    if note:
        state["notes"].append(note)

    # Unlock ALL ghosts whose threshold is newly crossed — no duplicates
    newly_unlocked = get_newly_unlocked(
        points_before=points_before,
        points_after=state["unlock_points"],
        already_unlocked=state["ghosts_unlocked"],
    )
    for ghost in newly_unlocked:
        state["ghosts_unlocked"].append(ghost["id"])

    # Compute next ghost for the response
    next_ghost = get_next_ghost(
        points=state["unlock_points"],
        already_unlocked=state["ghosts_unlocked"],
    )

    save_state(state)

    result_payload = {
        "acknowledged": True,
        "total_points": state["unlock_points"],
        "monster_method_phase": state["monster_method_phase"],
        "session_count": state["session_count"],
        "ghosts_newly_unlocked": [g["id"] for g in newly_unlocked],
        "next_ghost": next_ghost,
    }

    return {"result": result_payload}


# ---------------------------------------------------------------------------
# WRITER STATE — for the frontend to read current progress
# ---------------------------------------------------------------------------
@app.get("/state")
def get_state():
    """
    Returns full writer state plus computed ghost-progress fields for the frontend:
      - unlock_points:    total points earned
      - ghosts_unlocked:  list of unlocked ghost ids
      - next_ghost:       {id, title, threshold, points_remaining} or null if all unlocked
    """
    state = load_state()
    next_ghost = get_next_ghost(
        points=state["unlock_points"],
        already_unlocked=state["ghosts_unlocked"],
    )
    return {**state, "next_ghost": next_ghost}

@app.post("/state/reset")
def reset_state():
    """Dev-only: reset writer state to zero."""
    default = {
        "writer_id": WRITER_ID,
        "monster_method_phase": 0,
        "session_count": 0,
        "unlock_points": 0,
        "ghosts_unlocked": [],
        "tarot_history": [],
        "notes": [],
    }
    save_state(default)
    return {"reset": True}
