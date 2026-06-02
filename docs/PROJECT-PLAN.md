# Vesper Manor — Consolidated Project Plan

**Hackathon:** Napster Omniagent API · Microsoft Build 2026
**Window:** May 18 – June 7, 2026 · today is May 17 · ~21 days remaining
**Submission:** working build · 3-min demo video · public source · 500-word writeup
**Categories targeted:** Best Creative Use Case · Best Use of Memory Continuity · Best Multi-Surface Integration

---

## What we're building, in one paragraph

A voice- and visual-first AI writing companion experience set inside a haunted Victorian manor. The user is a writer. Vesper Blackwood — a gothic-horror author persona, mentorship-coded but sharp-tongued — meets them in the Parlor and guides them through the Monster Method plotting framework, archetypal tarot disruption, and prose exorcism (AI-ism removal). Memory persists across sessions. The longer the writer works, the more they unlock: ghost-encounter reveals that gradually expose the manor's deeper truth — *that mentorship here is a cycle, and the manor is selecting the next voice it intends to keep*. Vesper herself doesn't know the structure; her chaotic intuition only gives her flashes. The writer assembles it from fragments, while writing their own horror in parallel.

The horror is recursive: the platform is a horror premise.

---

## Architecture: Two-System Design

**Vesper (foreground)** — Napster Omniagent. The actor. She knows only what an in-character Vesper would plausibly know.

**The App (director)** — React frontend + Python/FastAPI backend. Holds the cycle, the unlocks, the ghost lore, the writer state. The truth lives here.

**The Manor Archivist (orchestrator)** — Either a backend service inside FastAPI calling OpenRouter (DeepSeek V4 Pro) directly, **or** a second Napster Companion routed by the app. Tasha's Letta Code Personal Pro plan is licensed for individual/hands-on use only (not for backend product integration), so the Letta-as-orchestrator path is off the table on the current subscription. Recommended: build the Archivist's logic in FastAPI, *and* if scope allows, create a second Napster Companion ("The Manor Archivist") for in-character reveal narration. Two Napster Companions collaborating is the cleanest agent-to-agent story for the hackathon category.

**The seam** — Napster Functions (Tools). When Vesper needs to do something the app owns, she invokes a Function and the backend responds. We control exactly what the response includes; the cycle layer never crosses the wire into Vesper's context.

```
                    ┌────────────────────┐
                    │  USER (writer)     │
                    │  Tasha for v1      │
                    └─────────┬──────────┘
                              │
                ┌─────────────▼──────────────┐
                │  React Frontend (Vercel)   │
                │  - Manor / Parlor UI       │
                │  - Napster Web SDK embed   │
                │  - Unlock reveal modals    │
                │  - Gamification surfaces   │
                └────┬──────────────────┬────┘
                     │                  │
        ┌────────────▼────┐    ┌────────▼─────────────┐
        │ Napster Cloud   │    │ FastAPI Backend       │
        │ - Vesper        │    │ (Railway)             │
        │ - Memory        │    │ - Writer state        │
        │ - Knowledge     │    │ - Unlock logic        │
        │ - Voice/Video   │◀──▶│ - Ghost lore          │
        │ - Functions ───┼────│ - Function endpoints  │
        └─────────────────┘    │ - exorcise_prose port │
                               └─────┬─────────────────┘
                                     │
                              ┌──────▼──────────────┐
                              │ Letta Agent         │
                              │ (Manor Archivist)   │
                              │ - Theme reading     │
                              │ - Reveal timing     │
                              │ OPTIONAL / v2 fall- │
                              │ back to rules       │
                              └─────────────────────┘
```

---

## Lore frame: Thread B locked

**Vesper is the previous writer.** She was mentored, became the current voice of the manor, and is now mentoring the next writer in the cycle. Whether she's protective ("trying to break the cycle for you") or predatory ("she IS the manor now and has chosen you") is the ambiguity each writer's playthrough resolves. The default leaning is protective — Vesper is on the writer's side against something she can't fully see.

**Vesper does not know any of this.** Her chaotic intuition gives her flashes. She has bad nights. She forgets things she shouldn't. She knows something is wrong with the manor; she does not know what. The LLM can never hold the answer because Vesper genuinely doesn't.

**The truth lives in the unlocks.** Each ghost reveal is a fragment of evidence. The writer assembles the picture over sessions. Memory continuity becomes load-bearing — the cycle reveal arc literally cannot exist without it.

**Anti-sycophancy now has narrative justification.** Vesper isn't hard on you because that's good mentorship. She's hard on you *because softness is what claimed the last writer*. The behavioral feature stops being a design choice and becomes a survival mechanism.

---

## Tech Stack

| Layer | Tool | Why | Account status |
|---|---|---|---|
| Frontend framework | React (Vite) | Napster Web SDK is React-native | — |
| Frontend hosting | Vercel | Tasha has it (plotwitch.info runs there) | ✓ |
| UI scaffolding | Lovable Lite | 1-year sub; speeds visual layer | ✓ |
| Backend framework | FastAPI (Python) | Reuses `exorcise_prose` from plotwitch.py; fast endpoint surface | — |
| Backend hosting | Railway | Tasha has it; sits alongside Grimoire + Matthew | ✓ |
| Foreground agent | Napster Omniagent | Vesper as Companion + Agent + Knowledge Base | API key ✓ |
| Background orchestrator | FastAPI service + OpenRouter (DeepSeek V4 Pro) direct | Letta Code Personal Pro not licensed for backend integration. Anthropic-direct keeps it simple and compliant. | API key needed |
| (Optional) Second agent | Napster Companion: "The Manor Archivist" | Native agent-to-agent orchestration inside Napster, no cross-platform licensing | uses existing Napster key |
| Personal dev assistance | Letta Code agents (existing seats) | Tasha's planning partner + personal infra during build sprint — exactly what Personal Pro is for | ✓ (20 seats) |
| Storage | JSON files in repo | No DB for v1; trivial state | — |
| LLM (backend orchestration) | DeepSeek V4 Pro via OpenRouter | Cheap, capable, single key Tasha already uses | ✓ |
| Source control | GitHub, public repo | Hackathon submission + Plot Witch portfolio | ✓ |
| Local dev runtime | Node 20 LTS + Python 3.11+ | Both required | confirm |

**Two-service deployment from day one** so we skip ngrok tunneling pain when Napster Functions call our backend.

---

## Decisions made (chronological)

| # | Decision | Source |
|---|---|---|
| 1 | Multimodal-first, no surface is "primary" or "fallback" | Tasha's correction, May 16 |
| 2 | More rooms are stretch goals, not deferred-by-default | Tasha's correction, May 16 |
| 3 | Memory architecture: Napster-native via `externalClientId` | ADR-001 |
| 4 | Writer identity: `wr_3caf9eb5ec75cfecc8cfb540ce4f` (hash of tashadriver@gmail.com) | config/writer-profile.json |
| 5 | Frontend stack: React (not Streamlit) | Tasha, May 16 |
| 6 | Frontend hosting: Vercel | Tasha, May 17 |
| 7 | PDF hosting for Knowledge Base: public GitHub repo via raw URLs | Tasha, May 16 |
| 8 | Anchor email: tashadriverwrites@gmail.com (saved in writer-profile.json as `tashadriver@gmail.com`) | Tasha, May 16 |
| 9 | Voice: pick from OpenAI Realtime set; custom voice deferred post-hackathon | Napster docs limitation |
| 10 | Persona prompt style: 2nd person, affirmative, in-character directives | feedback memory saved |
| 11 | Companion description v1.2 — Tasha's redline + visual details aligned to anchor | config/vesper-companion-payload.json |
| 12 | Lore frame: Thread B (the cycle), Vesper on writer's side by default | Tasha, May 17 |
| 13 | Architecture: two-system, Vesper-as-actor + App-as-director | ADR-002 pending |
| 14 | Manor Archivist runs in FastAPI backend + OpenRouter (DeepSeek V4 Pro) (Letta Code Personal Pro not licensed for backend integration). Optional second Napster Companion for in-character reveal narration. | Tasha clarification + Letta docs, May 17 |
| 15 | Backend: FastAPI on Railway, deployed from day 1 | this plan |
| 16 | UI scaffolding via Lovable, then port to manual React for integration | this plan |

---

## Open questions

1. **Hermes agent + orchestrator** — Tasha mentioned this exists but has bloat to clean. I don't know what Hermes is. Need a one-line description before I can place it.
2. **Description: final sign-off on v1.2?** Edits done (dropped nose rings + choker; kept lace gloves; aligned to anchor). Awaiting final yes to POST.
3. **Voice selection** — A/B test among `alloy`, `echo`, `shimmer`, `nova`, etc. against Vesper_Intro.mp4 reference. Will set up listening exercise once Agent is created.
4. **Ghost lore drafting** — none written yet; can scaffold the unlock-table architecture with placeholder text and you write the lore in parallel.
5. **PDF hosting URLs** — once public GitHub repo is up, I need the raw URLs for Monster Method PDF, TLD Style Guide, AI Writing Tics report, persona doc.

---

## Three-week timeline

### Week 1 (May 17–23) — Foundation
- ✅ Productivity scaffolding, dashboard
- ✅ Napster API docs read (Quickstart, Auth, Companion, Knowledge, Sessions, Overview)
- ✅ ADR-001 memory architecture
- ✅ Vesper Companion description v1.2 drafted and aligned to anchor
- ✅ Writer ID locked
- 🔲 Public GitHub repo initialized with .gitignore + README + .env.example
- 🔲 PDF assets uploaded to repo, public raw URLs captured
- 🔲 ADR-002 two-system architecture written
- 🔲 Tools/Functions docs read; Function surface designed
- 🔲 WebRTC channel + Messaging docs read
- 🔲 Vesper Companion created in Napster (POST /public/companions)
- 🔲 Knowledge Base created + files uploaded
- 🔲 Vesper Agent created (Companion + KB + voice)
- 🔲 Memory continuity test (two sessions, same externalClientId)
- 🔲 FastAPI backend scaffolded + deployed to Railway as `vesper-manor-api`
- 🔲 React frontend scaffolded (Lovable bootstrap → ported to local Vite project)
- 🔲 First end-to-end WebRTC session with Vesper

**Week 1 success criterion:** writer enters the Parlor in a browser, sees Vesper's avatar, has a real conversation with her, comes back the next day, Vesper remembers them.

### Week 2 (May 24–30) — Features
- 🔲 Tarot Function (`draw_tarot`) + backend implementation
- 🔲 Monster Method Function (`advance_monster_method_beat`) + state tracking
- 🔲 Prose Exorcism Function (port + expand exorcise_prose with AI Tics report patterns)
- 🔲 Manor Archivist Letta agent — minimal viable: theme detection, reveal-firing decision
- 🔲 Ghost lore v1 — at least 3 ghosts fully drafted (Tasha)
- 🔲 Unlock reveal UI — ghost-reveal modal, atmospheric, animation
- 🔲 Gamification surface — visible target progress in Parlor
- 🔲 Cross-session memory polish — Vesper references prior conversations naturally
- 🔲 Voice locked — A/B done, decision made

**Week 2 success criterion:** writer completes a Monster Method beat with Vesper, hits a target, sees a ghost reveal, the reveal text references something they actually wrote.

### Week 3 (May 31 – Jun 7) — Polish & Demo
- 🔲 Stretch rooms if time: Library or Office scoped + at least one shipped
- 🔲 Error handling, graceful failures, timeout recovery
- 🔲 Demo video script (3 min hard cap)
- 🔲 Demo video recording + edit
- 🔲 500-word writeup
- 🔲 Public README polish (hero image, story, screenshots, architecture diagram, link to plotwitch.info + tashadriver.com)
- 🔲 Final submission via hackathon landing page

**Week 3 success criterion:** the demo video makes a judge stop scrolling and want to play with it themselves.

---

## Task list (synced from current state)

### Completed
1. Set up Vesper Manor productivity scaffolding
2. Ingest Napster Omniagent API docs (priority pages)
3. Decide memory architecture (Napster-native via externalClientId)
6. Decide frontend stack (React)

### In progress / pending — Week 1 priorities
7. Memory test: two sessions, same externalClientId, verify recall
8. Pick the OpenAI Realtime voice that best fits Vesper
9. Initialize public GitHub repo (with secrets hygiene)
10. Vesper description: final sign-off on v1.2 visual refresh
14. Backend service (FastAPI on Railway) — scaffold + deploy
15. Write ADR-002: Two-system architecture
16. Design Function/Tool surface for Vesper
17. (new) Read Tools/Functions + WebRTC + Messaging docs
18. (new) Lovable scaffolding pass for Manor / Parlor visual shell
19. (new) Manor Archivist Letta agent — design + minimal implementation OR fallback to rule-based

### In progress / pending — Week 2/3
4. Build Week 1 foundation (umbrella; see weekly criteria)
5. Stretch: scope Library / Office / Conservatory rooms
11. Integrate AI Writing Tics report into exorcise_prose + Knowledge Base
12. Vesper voice sample — reference for voice A/B
13. Design unlock layer — Ghost reveals architecture

### New task being added now
20. (new) Clarify what Hermes agent + orchestrator is; decide placement

---

## Risk register

| Risk | Impact | Mitigation |
|---|---|---|
| Napster Function endpoints require public URL → Napster can't reach local dev | Blocks all Function testing | Deploy FastAPI to Railway from day 1 |
| Persona leak: LLM volunteers cycle details Vesper shouldn't know | Breaks the whole concept | Persona explicitly limits Vesper's self-knowledge; cycle data never enters her context window |
| Letta agent adds latency to unlock decisions | Demo feels laggy | Pre-cache decisions, or fall back to rule-based if testing shows lag |
| Voice doesn't match Vesper closely enough among OpenAI options | Character feels off in demo | A/B early; if no fit, text-only-with-voice-button as graceful fallback for v1 |
| Memory behavior not as described | Cycle reveal arc collapses | Run memory test in Week 1, before depending on it |
| Tasha's energy/health constraints during 3-week sprint | Scope risk | Scope drops before health; daily Matthew check-ins to triage |
| Lovable-to-manual-React port adds friction | Day or two of cleanup | Use Lovable for *visual layer only*; integration stays hand-coded |
| Public repo accidentally commits .env | Credentials exposed | .gitignore covers it; add `.env.example` showing var names only; pre-commit check |

---

## Next 48 hours — concrete moves

**For Tasha:**
1. Tell me what Hermes is.
2. Final sign-off on Vesper description v1.2 (or final edits) so I can POST the Companion.
3. Confirm `node --version` and `python --version` both return modern versions; install if needed.
4. Confirm OpenRouter (DeepSeek V4 Pro) key access (or create one at console.anthropic.com — needed for Letta + any backend orchestration).
5. *(optional, while I work)* Start drafting Ghost 1 lore — even rough notes help. Three sentences each is enough to seed the architecture.

**For me:**
1. Read Tools/Functions docs.
2. Read WebRTC channel + Messaging docs.
3. Write ADR-002: two-system architecture, documented before we build to it.
4. Sketch Function/Tool surface — every Function Vesper can call, what each returns, what each deliberately omits.
5. Sketch backend endpoint surface — what FastAPI exposes for the frontend + for Napster Function callbacks.
6. Initialize public GitHub repo structure (no commit yet — review with Tasha first).

---

## Reference: where everything lives

| Thing | Path |
|---|---|
| Project plan (this doc) | `vesper-manor-hackathon/docs/PROJECT-PLAN.md` |
| Memory ADR | `vesper-manor-hackathon/docs/ADR-001-memory-architecture.md` |
| Architecture ADR (pending) | `vesper-manor-hackathon/docs/ADR-002-two-system-architecture.md` |
| Napster docs notes | `vesper-manor-hackathon/docs/napster-api-notes.md` |
| Napster docs index | `vesper-manor-hackathon/docs/napster-api-index.md` |
| Vesper description draft | `vesper-manor-hackathon/docs/vesper-companion-description-v1.md` |
| Vesper Companion JSON payload | `vesper-manor-hackathon/config/vesper-companion-payload.json` |
| Writer profile + externalClientId | `vesper-manor-hackathon/config/writer-profile.json` |
| AI Writing Tics report | `vesper-manor-hackathon/docs/AI Writing Tics & Constraint Reference.md` |
| Vesper reference images | `vesper-manor-hackathon/assets/vesper-reference/` |
| Vesper voice sample | `vesper-manor-hackathon/assets/voice-samples/Vesper_Intro.mp4` |
| API key (gitignored) | `.env` at project root |
