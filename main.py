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
from fastapi.responses import JSONResponse, FileResponse
from dotenv import load_dotenv

from exorcise import exorcise_prose
from tarot import draw_tarot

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
# TEMPORARY — KB source serving (REMOVE AFTER KB INGESTION)
# Napster KB ingestion only fetches from public URLs. Rather than push Tasha's
# proprietary materials to public GitHub, we serve them transiently from here
# behind an obscure token path, let Napster ingest once, then delete this block
# and the kb_temp/ folder. See teardown note in HANDOFF.md.
# ---------------------------------------------------------------------------
KB_TEMP_TOKEN = "***REDACTED***"
KB_TEMP_DIR = Path(__file__).parent / "kb_temp"

@app.get("/kb-src/{token}/{filename}")
def kb_src(token: str, filename: str):
    if token != KB_TEMP_TOKEN:
        raise HTTPException(status_code=404, detail="Not found")
    # prevent path traversal — only serve flat files in kb_temp
    safe = KB_TEMP_DIR / Path(filename).name
    if not safe.is_file():
        raise HTTPException(status_code=404, detail="Not found")
    return FileResponse(safe)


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
    """
    body = await request.json()
    args = body.get("arguments", body)  # Napster may wrap in arguments

    state = load_state()

    phase = args.get("phase")
    note = args.get("note", "")
    points = args.get("points", 1)

    if phase is not None:
        state["monster_method_phase"] = max(state["monster_method_phase"], phase)

    state["unlock_points"] += points
    state["session_count"] += 1

    if note:
        state["notes"].append(note)

    # Check ghost unlocks (thresholds TBD — placeholder logic)
    unlocked = None
    if state["unlock_points"] >= 5 and "ghost_1" not in state["ghosts_unlocked"]:
        state["ghosts_unlocked"].append("ghost_1")
        unlocked = "ghost_1"

    save_state(state)

    response = {
        "result": {
            "acknowledged": True,
            "total_points": state["unlock_points"],
            "monster_method_phase": state["monster_method_phase"],
            "session_count": state["session_count"],
        }
    }
    if unlocked:
        response["result"]["ghost_unlocked"] = unlocked

    return response


# ---------------------------------------------------------------------------
# WRITER STATE — for the frontend to read current progress
# ---------------------------------------------------------------------------
@app.get("/state")
def get_state():
    return load_state()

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
