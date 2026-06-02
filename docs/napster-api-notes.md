# Napster Omniagent API — Notes from Docs

> Read 2026-05-16. Sources: developers.napster.com/docs. Six pages read in first pass.

## API Basics

- **Base URL:** `https://companion-api.napster.com`
- **Auth header:** `X-Api-Key: <key>`
- **Auth scope:** key is org + project scoped
- **Failure mode:** 401 if missing/expired/invalid
- **Server-side only.** Never expose key in client-side code.
- **Deployment types when generating a key:**
  - `Napster` — Napster manages model infrastructure. No Azure credentials needed. **← USE THIS while Azure access is pending.**
  - `Custom` — bring your own Azure OpenAI deployment.
- **Provider:** Azure OpenAI is the LLM provider. We're not bringing our own — we run on Napster-managed.

## The Three Primitives

### 1. Companion (the persona shell)
`POST /public/companions`

Fields:
| Field | Required | Notes |
|-------|----------|-------|
| `description` | ✓ | **Becomes the system prompt foundation.** This is where Vesper's persona lives. |
| `firstName` / `lastName` | – | "Vesper" / "Blackwood" |
| `pictureUrl` | – | URL to image → avatar generation |
| `gender` | – | `male` / `female` / `nonBinary` |
| `ethnicity` | – | from `GET /public/companions/ethnicities` |
| `tags` | – | key-value labels |
| `headline` | – | Set via PATCH after create (e.g., "Gothic Horror Author") |

Also: **2,000+ stock companions** via `GET /public/companions/napster-stock` — useful for prototyping the connection flow before custom Vesper is ready.

### 2. Agent / Omniagent (the deployable)
`POST /public/agents`

```json
{
  "companionId": "comp_xxx",
  "name": "Vesper Blackwood",
  "voiceId": "alloy",
  "knowledgeBaseId": "kb_xxx",
  "functions": ["func_xxx"],
  "providerSettings": { "temperature": 0.7 }
}
```

Returns an `id`. Deploy via channels.

### 3. Knowledge Base / Collection (RAG)
`POST /public/knowledge-bases` with `{ name, provider: "azureOpenAI" }`

Then `POST /public/knowledge-bases/{kbId}/files` with `{ url: "publicly-accessible-url" }`.

**Supported file types:** `.pdf` (50MB), `.docx` (50MB), `.doc` (10MB), `.txt` (10MB), `.md` (10MB), `.png` (10MB), `.jpeg` (10MB)

**One KB per agent per session.** If we need multiple sources, combine into one KB. So: Monster Method PDF + TLD Style Guide + Vesper Persona doc → ONE collection.

**Files must be at a publicly-accessible URL** — Napster downloads them. We'll need to host the PDFs somewhere reachable (S3, GitHub raw, or similar) before upload.

**File summaries matter.** Per-file `summary` improves retrieval. Use them well.

## Memory — The Cleanest Win

**`externalClientId` on session connection = cross-session memory.** That's the whole story.

```
POST /public/agents/{agentId}/connections
{
  "channelType": "webrtc",
  "externalClientId": "user_12345"
}
```

Memory is scoped to **companion + externalClientId pair**:
- Same user + same companion = remembers previous sessions
- Same user + different companion = fresh memory (good — Vesper's memory isn't shared with other agents)
- Different user + same companion = treated as new person

**Constraint on the ID:** `^[A-Za-z0-9_-]{1,32}$`. So we can't pass an email or UUID directly — hash or map first.

**User context per-session:** `externalClientProfile` is an unstructured object. Pass writer name, current project, draft stage, anything. Agent can reference it.

**Tagging:** `tags` on per-session connections — for analytics. We'll tag sessions with manor room, session goal, etc.

## Channels (multi-surface)

| Channel | Use | SDK |
|---------|-----|-----|
| **WebRTC** | Browser, full multimodal (video avatar + voice + text) | `npm install @touchcastllc/napster-companion-api` |
| **WebSockets** | Audio-only sessions, custom integrations | – |
| **SIP** | Inbound phone calls | – |

WebRTC is the Parlor's primary channel. WebSocket = phone-style alternate path. SIP = post-hackathon.

**Web SDK is React-friendly** — official examples are React. Vue/Angular/vanilla also supported.

```jsx
import { NapsterCompanionApiSdk } from "@touchcastllc/napster-companion-api";
import "@touchcastllc/napster-companion-api/styles";

const result = await NapsterCompanionApiSdk.init(token, {
  mountContainer: containerRef.current,
  position: "bottom-right",
});
```

## Capabilities (worth bookmarking)

| Capability | Detail |
|------------|--------|
| Real-time 2D avatars | Lip sync + natural expressions — **Vesper has visual presence** |
| Memory | Cross-session, cross-channel, scoped to companion+client |
| Tools / Functions | Custom functions agent can invoke (exorcise_prose, draw_tarot, advance_beat_sheet) |
| Latency | ~300ms |
| Multilingual | ~30 languages |
| Safety | Content moderation, crisis detection, topic restrictions — always on |
| Green screen | `providerConfig.useGreenVideo: true` lets us composite Vesper over the manor background |

**Green screen is huge.** It means we can put Vesper over a Victorian parlor backdrop in our UI instead of her default avatar background.

## Session Configuration (per-connection options)

| Option | What |
|--------|------|
| `externalClientId` | Cross-session memory |
| `externalClientProfile` | User metadata for personalization |
| `tags` | Key-value labels for analytics (per-session connections only) |
| `disableIdleTimeout` | Keep open indefinitely — useful for long writing sessions |
| `providerConfig.useGreenVideo` | Green-screen avatar for compositing |

## Stuff to Read Next

1. Agent Configuration — voice options, channel overrides
2. WebRTC channel doc — Web SDK details, framework examples
3. Tools / Functions — for tarot, exorcism, beat-sheet advancement
4. Messaging (Server Events + Client Commands) — runtime control during sessions
5. Get Started: Build Your Omniagent — full assembly walkthrough
