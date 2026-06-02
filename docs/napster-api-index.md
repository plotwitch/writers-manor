# Napster Omniagent API — Documentation Index

> Source sitemap from Napster docs. Each link is a section I'll fetch as needed — not ingesting all at once.
> Saved: 2026-05-16

## Top Level
- [Overview](/docs)
- [What's New](/docs/whats-new)

## Introduction
- [Quickstart](/docs/introduction/quickstart)
- [Authentication](/docs/introduction/authentication)

## Build Your Omniagent
- [Get Started](/docs/building-your-omniagent/overview) — build and assemble first Omniagent
- [Agent Configuration](/docs/building-your-omniagent/configuration) — all settings for create/update
- [Manage Your Agent](/docs/building-your-omniagent/managing) — list/update/delete
- [Companion](/docs/building-your-omniagent/companion) — visual identity + personality **← VESPER LIVES HERE**

### Tools
- [Using Tools](/docs/building-your-omniagent/tools/using-tools) — how tools work, how to attach
- [Creating Tools](/docs/building-your-omniagent/tools/custom-tools) — create/manage custom tools

### Knowledge
- [Files](/docs/building-your-omniagent/knowledge/files) — upload docs to knowledge collections **← MONSTER METHOD + TLD STYLE GUIDE GO HERE**
- [FAQs](/docs/building-your-omniagent/knowledge/faqs) — curated Q&A pairs

## Deploy Your Omniagent
- [Get Started](/docs/deploying-your-omniagent/overview) — deploy to web, WebSocket, or phone
- [Session Configuration](/docs/deploying-your-omniagent/session-configuration) — memory, user context, tags, channel overrides **← MEMORY CONTINUITY LIVES HERE**

### Channels (multi-surface)
- [WebRTC](/docs/deploying-your-omniagent/channels/webrtc) — browser via Web SDK
- [WebSockets](/docs/deploying-your-omniagent/channels/websockets) — audio-only sessions
- [SIP](/docs/deploying-your-omniagent/channels/sip) — phone calls

### Messaging
- [Overview](/docs/deploying-your-omniagent/messaging/overview) — events + commands during session
- [Server Events](/docs/deploying-your-omniagent/messaging/server-events)
- [Client Commands](/docs/deploying-your-omniagent/messaging/client-commands)

## Monitor Your Omniagent
- [Sessions](/docs/monitoring-your-omniagent/sessions) — list sessions, filter, get transcripts

## FAQs & Guides
- [FAQs](/docs/faq)
- [Create a Resource in Azure Portal](/docs/guides/azure-resource)

## Migrations (lower priority — we're new)
- [From Per-Session Connections to Omniagent](/docs/migrations/connections-to-agents)
- [From SIP Agents to Omniagent](/docs/migrations/sip-agents-to-agents)

## API Reference
- [API Reference root](/docs/api-reference)

### Agents
- `GET /public/agents` · `POST /public/agents`
- `GET/PATCH/DELETE /public/agents/{agentId}`
- `POST /public/agents/{agentId}/connections`
- `GET/PUT/DELETE /public/agents/{agentId}/channels/{channelType}` — per-channel config

### Companions
- `GET/POST /public/companions`
- `GET/PATCH/DELETE /public/companions/{companionId}`
- `GET /public/companions/ethnicities`
- `GET /public/companions/semantic`
- `GET /public/companions/napster-stock` — pre-built starting points
- `GET /public/napster-companions`

### Connections
- `POST /public/connections`
- `POST /public/ws-connections`

### FAQs
- Collection CRUD: `GET/POST /public/faqs`, `GET/PATCH/DELETE /public/faqs/{faqCollectionId}`
- Item CRUD: `GET/POST /public/faqs/{faqCollectionId}/items`, `GET/PATCH/DELETE /public/faqs/{faqCollectionId}/items/{faqId}`

### Functions (custom tools)
- `GET/POST /public/functions`
- `GET/PUT/DELETE /public/functions/{functionId}`

### Knowledge Bases
- `GET/POST /public/knowledge-bases`
- `GET/PATCH/DELETE /public/knowledge-bases/{knowledgeBaseId}`
- File mgmt: `GET/POST /public/knowledge-bases/{knowledgeBaseId}/files`
- File ops: `GET/DELETE/PATCH-summary/GET-download-url` on `/files/{fileId}`

### Sessions
- `GET /public/sessions` · `GET /public/sessions/{sessionId}`

### SIP
- `GET/POST /public/sip-connections`
- `GET/PATCH/DELETE /public/sip-connections/{sipConnectionConfigurationId}`
- `POST /public/sip-connections/{sipConnectionConfigurationId}/status`
- `GET /public/sip-connections/{sipConnectionConfigurationId}/errors`

---

## First-Pass Architectural Read (before fetching pages)

**Three primitives that map directly to Vesper Manor:**

1. **Companion** = persona shell (visual + personality). Vesper Blackwood is a Companion.
2. **Agent** (Omniagent) = the deployable thing wrapping a Companion + tools + knowledge + channels. The Manor app talks to an Agent.
3. **Knowledge Base** = file-grounded retrieval. Monster Method PDF + TLD Style Guide + Vesper persona doc all go here.

**Memory continuity lives in `Session Configuration`** — per-session memory, user context, tags, channel overrides. That's the seam between sessions where cross-visit memory persists.

**Multi-surface = Channels**: WebRTC (browser/web), WebSockets (audio-only), SIP (phone). Three surfaces, one Agent. That's the "multi-surface integration" judging criterion in API-native form.

**Tools / Functions** = how Vesper gets to call `draw_tarot()`, `exorcise_prose()`, advance Monster Method beat sheet. These become custom Functions.

## Read Queue (priority order)

1. Quickstart — get the hello-world flow
2. Authentication — set up the key
3. Companion + Agent Configuration — understand persona surface
4. Knowledge → Files — load Monster Method + style guide
5. Session Configuration — memory model
6. Channels (WebRTC + WebSockets) — both, not just one
7. Tools / Functions — for tarot, exorcism, beat sheet
8. Messaging (Server Events, Client Commands) — runtime control
9. Sessions API — monitoring + transcripts for demo
10. SIP — last, lowest priority for v1 demo
