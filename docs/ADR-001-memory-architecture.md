# ADR-001 — Memory Architecture

**Date:** 2026-05-16
**Status:** Accepted
**Decision owner:** Matthew (architect) — confirmed against Napster docs

## Context

Vesper Manor needs cross-session memory continuity. The "Best use of memory continuity" judging category at 30% API-use weight makes this *the* feature to nail. Original Cassian #1 plan listed three options: Letta, file-based, or hybrid. None of those plans had read the Napster docs.

After reading Napster's Session Configuration documentation, memory is a native first-class capability.

## Decision

**Use Napster-native memory exclusively, via `externalClientId` on session connections.**

No Letta. No file-based hybrid. No DB layer for memory.

## How it works

When opening a WebRTC/WebSocket session with Vesper:

```
POST /public/agents/{vesperAgentId}/connections
{
  "channelType": "webrtc",
  "externalClientId": "<writer_id_hash>",
  "externalClientProfile": {
    "writerName": "Tasha",
    "currentProject": "Untitled Horror Novel",
    "currentBeat": "Monster Method Phase 3",
    "lastSession": "2026-05-15"
  }
}
```

Memory persists scoped to `(companion_id, externalClientId)`. Vesper remembers what was said across sessions. Different writers get isolated memory.

## ID Constraint Handling

`externalClientId` must match `^[A-Za-z0-9_-]{1,32}$`. We can't pass an email, UUID, or arbitrary user ID directly.

**Approach:** Hash the writer's identifier (email, username, or generated UUID) to a short base32 or hex string ≤32 chars. Store the mapping locally in our session store so we can produce the same ID consistently for the same writer.

```python
import hashlib
def writer_to_id(writer_email: str) -> str:
    return "wr_" + hashlib.sha256(writer_email.encode()).hexdigest()[:28]
```

## What still lives outside Napster

Napster handles **conversation memory**. We still need light local state for:

1. **Writer profile** — email-to-externalClientId mapping, display name, project title
2. **Manor state** — which room they're in, which targets they've hit, what's unlocked (the gamification layer)
3. **Beat sheet artifacts** — the actual outline/document they're building (Napster shouldn't be the source of truth for the user's manuscript)

For hackathon scope, this is a single JSON file per writer or a simple SQLite store. No DB infrastructure needed.

## Why this beats the alternatives

| Option | Verdict |
|--------|---------|
| Letta | Redundant. We'd be stacking memory frameworks. |
| File-based hybrid | Adds work without adding capability. |
| Napster-native | Already exists, scoped correctly, ships as a feature of the platform we're using. |

## What it costs us

We can't introspect or inject memory contents directly — Napster owns the storage. If the demo needs to *show* Vesper remembering something specific, we'll seed the memory by running a setup session before the recording.

## Risk

Memory behavior across sessions is undocumented in detail. We don't yet know:
- How much context Vesper recalls per session (full history? summarized?)
- Whether we can manually inject memory entries
- Rate limits on per-(companion, externalClientId) pairs

**Mitigation:** Run a memory test early — two sessions same `externalClientId`, see what carries over. This is a Week 1 task.

## Status of related decisions

- LLM provider: **Napster-managed Azure OpenAI** (deployment type `Napster` on key generation). Tasha doesn't need her own Azure resource for the hackathon. Custom Azure deployment deferred.
- Storage for writer/manor state: **JSON files for hackathon scope**. SQLite if file approach gets messy.
