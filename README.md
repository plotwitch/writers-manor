# The Writer's Manor

A voice-first AI writing companion built on the [Napster Omniagent API](https://developers.napster.com/docs).

**Live demo:** [writers-manor.monster](https://writers-manor.monster)  
**Password:** `ImmersiveBrainstorming`

---

## What It Does

The Writer's Manor deploys a persistent AI persona — **Vesper Blackwood**, a gothic writing mentor — to guide fiction writers beat-by-beat through the **Monster Method**, a proprietary 30-beat plotting framework.

Vesper doesn't validate. She coaches. She identifies where a writer's concept breaks, tells them exactly how to fix it, and doesn't advance the story until the beat is earned.

---

## How It Uses the Napster Omniagent API

| Capability | Implementation |
|---|---|
| **Identity** | Vesper Blackwood — persistent persona with defined voice, aesthetic, and anti-sycophantic coaching disposition |
| **Memory** | Session continuity across returns; Vesper greets writers with a reference to their last completed beat |
| **Knowledge** | RAG-grounded in the Monster Method beat sheet, Gothic fiction style guides, and an AI-prose pattern reference |
| **Actions** | Three server-side functions: Prose-Exorcism Engine, Archetypal Tarot-Prompt Generator, Progress Recorder webhook |
| **Channels** | WebRTC (browser voice + avatar), WebSocket (state sync between Parlor and Library) |

---

## Architecture

```
React/Vite frontend
  └── The Conductor (state management layer)
        ├── Parlor view — Vesper Blackwood via Omniagent WebRTC
        └── Library view — beat manuscript, synced via WebSocket

FastAPI backend (Railway)
  ├── Prose-Exorcism Engine       — 11-category AI-writing detector
  ├── Archetypal Tarot-Prompt Generator — breakthrough prompts for stuck writers
  └── Progress Recorder (record_progress webhook) — beat capture + Ghost State Machine
```

**Ghost State Machine** — atmospheric milestone progression (5 ghost reveals) is handled entirely in the app layer, separate from the agent. Vesper reacts to the atmosphere; she doesn't know about the underlying code. This separation is intentional.

---

## Tech Stack

- **Frontend:** React / Vite
- **Backend:** FastAPI, deployed on Railway
- **AI Layer:** Napster Omniagent API (WebRTC + WebSocket)
- **Knowledge Base:** RAG over Monster Method + Gothic style guides + AI-prose patterns

---

## Hackathon Categories

- Best Creative Use Case
- Best Use of Memory Continuity
- Best Multi-Surface Integration

---

## Running Locally

```bash
# Backend
cd backend
pip install -r requirements.txt
uvicorn main:app --reload

# Frontend
cd frontend
npm install
npm run dev
```

Set your `NAPSTER_API_KEY` in a `.env` file before running.

---

*AI models were used to execute described narrative intent as functional code.*
