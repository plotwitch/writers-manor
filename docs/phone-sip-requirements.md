# Phone (SIP) — "Call the Manor" — Requirements & Room to Leave

> Greenlit. Not built yet. This captures everything needed so the architecture leaves the right-shaped hole. Vesper-on-the-phone = same agent, same persona, reached by calling a number.

## What Napster provides vs. what we provide
- **Napster provides:** the agent, the voice, the conversation. SIP is just another way *in* to the same Vesper.
- **We provide:** the **phone number + SIP trunk** from an outside telephony provider (Twilio, Vonage, Telnyx, etc.). **Napster does NOT give out numbers.** This is the one piece that needs Tasha's account + a small monthly cost (a Twilio number is ~$1–2/mo + per-minute usage).

## The three setup calls (when we build it)
1. **Agent exists** — `POST /public/agents` (already done: agent `01def8aa-…`). Reused as-is.
2. **Register the SIP channel** — `PUT /public/agents/{agentId}/channels/sip`
   - Optional `humanHandoff` (transfer to a live human extension) — we skip this.
3. **Connect the trunk** — `POST /public/sip-connections`
   - `settings`: `server`, `port` (5060), `domain`, `username`, `password` — these come from the telephony provider's SIP trunk.

## Voice-only behavior
- Agent needs `voiceId` (we have `shimmer`) + `turnDetection` + `noiseReduction`. No avatar/screen on a phone call — voice only. The same persona prompt works; the manor "rooms" guidance still makes sense by ear.

## Shared memory phone ↔ web — OPEN QUESTION (the room to leave)
- The promise: break a beat on a phone call, open the Parlor later, Vesper remembers. That requires the **same `externalClientId` (writer id)** on the SIP call as on the web session.
- **Napster's SIP docs do NOT document setting `externalClientId` per call.** So shared memory across phone + web is **unconfirmed** — we'd verify with a test call (or ask the devs, via Tasha's Discord line) before promising it.
- **Room to leave in our architecture (already true):** memory + flow state key off the **writer id** (`wr_3caf9eb5…`), not off the browser. The backend `writer_state.json` is keyed by writer, and `/token` already passes the writer id as `externalClientId`. So *if* SIP can carry the same id, phone and web converge with zero rework. We keep all identity on the writer id — no browser-only assumptions.

## What to tell Tasha to unlock it
1. Open a **Twilio** (or similar) account; buy one phone number with **SIP trunking** enabled.
2. Hand me the trunk credentials (server/domain/username/password).
3. I run the two API calls and we test a call — including whether memory carries from phone to web.

## Demo framing
"Authors grab the nearest thing when inspiration strikes — usually their phone. Call the manor, and Vesper picks up. The beat you break on a walk is waiting in the Parlor when you sit down." Strong multi-surface story; genuinely useful, not a checkbox.
