# The Parlor — Conversation Flowchart (v1 draft)

> Draft by Matthew, 2026-05-30, from *Driver's Monster Method*. Tasha to redline.
> Design rule: the persona prompt makes Vesper a *character*; this flow makes the Parlor an *experience*. A "conductor" in the app runs this flowchart and feeds Vesper her cues live (via Napster `send_message` system nudges), while she improvises in voice. The ghost reveals are delivered by the **app**, never by Vesper — she only gets the shiver.

---

## The shape: one LOOP, repeated per beat, across many sessions

The Monster Method is ~30 beats over 6 stages — a whole novel. A writer works **one beat at a time**, and memory carries the thread between visits. So the core is a repeatable loop, and the macro-arc is the 6 stages. **Milestones = stage completions = ghost reveals.**

```
ARRIVAL → (first time? ORIENT) → ┌─ BEAT LOOP ─┐ → stage done? → GHOST REVEAL → next stage
                                 │  frame      │
                                 │  brainstorm │
                                 │  crystallize│
                                 │  capture →  │  (Library)
                                 │  return     │
                                 └─────────────┘  (repeat per beat)
```

---

## Nodes

### 0 — ARRIVAL
- **First-timer:** signature greeting (the "seeking absolution" line) → go to ORIENT.
- **Returning writer:** Vesper references the last beat from memory ("Last time we cracked your inciting incident. Ready for the doorway?") → resume BEAT LOOP at the saved beat.
- *Conductor:* checks writer state (new vs returning + current beat) and sets the opening cue.

### 1 — ORIENT (first-timers only)
- Vesper explains the manor, simply: *"Two rooms matter. Here — the Parlor — you and I break the story open. The Library is where you write each beat down. We go one beat at a time. Slow is fine."*
- Sets the loop expectation so the writer never feels lost.

### 2 — THE BEAT LOOP (the repeatable core)
For the **current** Monster Method beat:
- **2a · Frame** — Vesper names the beat and its job: *"We're on your Opening Image — the snapshot of your hero's world before the first crack. Paint it for me."*
- **2b · Brainstorm** — guided dialogue: reflect → name the craft move → one sharp question → give them room. Tools surface naturally: **tarot** when they stall or play safe; **prose exorcism** if they share prose.
- **2c · Crystallize** — when the beat lands, Vesper marks it plainly: *"That's your opening. A nursery with one toy already facing the wrong way."*
- **2d · Choose the pace (the fork)** — once a beat lands, the writer picks: **capture it now** in the Library, or **keep going** and break the next beat. Some writers want one at a time; others batch three, or a whole stage, then capture. A **"Continue" button** in the UI makes the fork explicit, and Vesper offers it in voice too: *"Bank it now, or shall we keep pulling thread?"*
- **2e · Capture & return** — when the writer chooses to capture, the beat (or the batched beats) get written in the Library → **`record_progress` fires** for each → state advances. Returning resumes at the next unbroken beat → loop to 2a.
- *Conductor:* tracks "beats broken but not yet captured" so a writer can run several loops before banking, and so points/ghost-progress still credit correctly when they do.

### 3 — STAGE MILESTONE → THE UNRAVEL + GHOST REVEAL
Each time a **stage** completes:
- **The unravel pause:** the air shifts. Vesper *feels* it and reacts without understanding — *"…Did it just get cold? Huh. Old houses."* Her intuition flickers; she shakes it off. (She never explains it — she can't; she doesn't know.)
- **The app delivers the ghost reveal** — the atmospheric modal, in Tasha's words. This is the secret arc advancing, outside Vesper's awareness.
- *Conductor:* on the points threshold crossing, fire the ghost modal **and** send Vesper a system cue to act unsettled (without the why). Then resume at the next stage's first beat.

### 4 — SESSION CLOSE / RESUME
- State persists. Next visit resumes at the saved beat (returning-writer ARRIVAL). This is where memory-continuity *is* the product.

### 5 — COMPLETION (Stage VI done)
- The beat sheet is finished. The final reveal lands; Vesper's closing beat.

---

## Ghost reveals ↔ Monster Method milestones

5 ghosts, mapped to the 5 major stage boundaries (Stage VI folds into the last):

| Ghost | Fires when… | Monster Method milestone |
|---|---|---|
| Ghost 1 — *The First Whisper* | Stage I complete | Turning Point #1 / "Meet the Monster" |
| Ghost 2 | Stage II complete | "Break Into 2" — accepting the call |
| Ghost 3 | Stage III complete | Midpoint / Point of No Return |
| Ghost 4 (darkest) | Stage IV complete | Black Moment / Dark Night of the Soul |
| Ghost 5 (the truth) | Stage V–VI complete | True Cost Revealed / Final Image |

*Implementation:* `record_progress` awards points per captured beat; ghost thresholds in `ghosts.py` get tuned so each ghost unlocks at its stage boundary. (Current placeholder thresholds 5/12/22/35/50 — I'll align them to the beats-per-stage once the mapping's locked.)

---

## How the ghost stories are told (delivery) — LOCKED
- **App-delivered, in the modal: image + text, the text scrolling** (Tasha's words over an atmospheric image). The modal grows from the text-only one already built.
- **Optional whisper at the chill** — a short atmospheric whisper when Vesper feels the cold. Nice-to-have, low priority. **NOT Tasha's voice** (hard no). A found/sound-design whisper only.
- **Never** Vesper's voice (she can't hold the secret). **No** video for v1.

---

## Phone (SIP) — the "nearest thing" surface — GREENLIT
Authors grab the closest thing when an idea strikes — usually the phone. So: **call the manor's number and Vesper picks up.** A voice note that talks back. This is the same agent (same memory, same persona) reached over SIP instead of the browser, so a writer can break a beat on a walk and have it remembered when they open the Parlor later. Covers "Best Multi-Surface Integration" with a genuinely useful feature, not a checkbox.
- *Build:* a phone number from a SIP provider, pointed at the agent's SIP channel. Same writer identity ties the call's memory to the web session.

## Demo path (what a 3-min demo shows)
Arrival → orient → frame Opening Image → brainstorm → "take it to the Library" → return → finish Stage I → **cold draft + Ghost 1 reveal** → resume. One full loop + one reveal = the whole concept, felt.

---

## Open questions for Tasha
1. Ghost↔stage mapping above — right, or do you want reveals at different points?
2. Delivery: text-only for v1, or text + audio whisper?
3. Should ambient micro-chills (a creak, a flicker) happen *between* milestones for flavor, or only at the big reveals?
