/**
 * useConductor — The Parlor conversation flow engine
 *
 * Implements the flowchart from parlor-conversation-flow.md as a React hook.
 * Drives the beat loop, sends steering cues to Vesper, records progress,
 * and fires ghost reveal callbacks on TURNING-POINT crossings (per Tasha's
 * 2026-06-01 direction: ghosts fire at the 5 Turning Points + Final Image,
 * not at arbitrary point thresholds).
 *
 * STATE MACHINE (per beat):
 *   idle → framing → brainstorming → crystallized
 *   At crystallized: writer picks Continue (advance, skip capture) or Capture
 *   Capture calls record_progress per queued beat, then re-fetches /state.
 *
 * PERSISTENCE:
 *   currentBeatIndex, beatsBrokenNotCaptured, and revealedTurningPoints
 *   live in localStorage. Cross-device / phone-call persistence is a
 *   backend follow-up — the backend /state endpoint already tracks
 *   points; we just need the beat index stored per-user there too.
 *
 * CUE WORDING:
 *   Edit vesperCue fields in monsterMethod.js — no changes needed here.
 *
 * GHOST REVEAL WORDING + TITLES:
 *   The 5 ghost reveal texts live in components/GhostModal.jsx, keyed by
 *   title. The titles below are what this conductor sends.
 *
 * ARRIVAL CUES:
 *   Edit FIRST_TIMER_CUE and RETURNING_CUE below.
 */

import { useState, useEffect, useCallback, useRef } from "react";
import { ALL_BEATS, STAGES, TOTAL_BEATS } from "./monsterMethod.js";

/* ── Storage keys ─────────────────────────────────── */
const LS_BEAT_INDEX = "vesper_beat_index";
const LS_QUEUED_BEATS = "vesper_queued_beats"; // beat ids not yet captured
const LS_REVEALED_TPS = "vesper_revealed_tps"; // turning point ids already fired

/* ── Turning-point reveal map ──────────────────────
   Each Turning Point beat maps to a ghost reveal title.
   The 5 reveals (in order through the story):
     1. The First Whisper — at TP1
     2. First Contact     — at TP2 (the "first scare")
     3. The Midpoint      — at TP3
     4. The Dark Night    — at TP4
     5. The Final Image   — at TP5 (the ending)

   The lore for each is in components/GhostModal.jsx GHOST_REVEALS. */
const TP_REVEAL_MAP = {
  "beat-tp1":         { title: "The First Whisper" },
  "beat-tp2":         { title: "First Contact" },
  "beat-tp3":         { title: "The Midpoint" },
  "beat-tp4":         { title: "The Dark Night" },
  "beat-tp5":         { title: "The Final Image" },
};

/* ── Backend URLs (proxied via vite.config) ─────── */
const RECORD_PROGRESS_URL = "/functions/record_progress";
const STATE_URL = "/state";

/* ── Debug flag — set to true to see all cues in console ── */
const DEBUG_CUES = true;

/* ── Cue wording — SWAP ZONE ─────────────────────────────────────────────
   These strings are what gets injected into Vesper's context.
   Keep them SHORT (1–2 sentences). The conductor prefixes "[Flow] " for you.
   ──────────────────────────────────────────────────────────────────────── */

/** Ghost / milestone shiver cue — what Vesper feels when a stage completes */
const SHIVER_CUE =
  "A cold draft passes through the room. React with a brief involuntary shiver or unease — just a flicker — then brush it off. Do not explain it. Do not mention ghosts.";

/** First-timer arrival cue */
const FIRST_TIMER_CUE =
  "The writer is new to the manor. Give your signature greeting, then orient them simply: this is the Parlor — where we break stories open one beat at a time. The Library is where we write them down. Slow is fine.";

/** Returning writer arrival cue — {beatName} is replaced at runtime */
const RETURNING_CUE =
  "The writer is returning. Welcome them back and reference that we're picking up at '{beatName}'. Don't over-explain — just make them feel held and ready to continue.";

/* ── Beat loop phase labels ───────────────────────── */
export const PHASE = {
  IDLE: "idle",
  FRAMING: "framing",
  BRAINSTORMING: "brainstorming",
  CRYSTALLIZED: "crystallized",
};

/* ═══════════════════════════════════════════════════════════════════════ */

function loadState() {
  try {
    const idx = parseInt(localStorage.getItem(LS_BEAT_INDEX) ?? "0", 10);
    const queued = JSON.parse(localStorage.getItem(LS_QUEUED_BEATS) ?? "[]");
    const revealedTPs = new Set(JSON.parse(localStorage.getItem(LS_REVEALED_TPS) ?? "[]"));
    return {
      beatIndex: Number.isFinite(idx) ? Math.max(0, Math.min(idx, TOTAL_BEATS - 1)) : 0,
      queuedBeats: Array.isArray(queued) ? queued : [],
      revealedTPs,
    };
  } catch {
    return { beatIndex: 0, queuedBeats: [], revealedTPs: new Set() };
  }
}

function saveState(beatIndex, queuedBeats, revealedTPs) {
  try {
    localStorage.setItem(LS_BEAT_INDEX, String(beatIndex));
    localStorage.setItem(LS_QUEUED_BEATS, JSON.stringify(queuedBeats));
    localStorage.setItem(LS_REVEALED_TPS, JSON.stringify([...revealedTPs]));
  } catch {
    // localStorage unavailable — silent degradation
  }
}

function sendCue(instanceRef, text) {
  const instance = instanceRef.current;
  if (!instance) {
    if (DEBUG_CUES) console.log("[Conductor] No SDK instance yet — cue not sent:", text);
    return;
  }
  try {
    const cue = `[Flow] ${text} Keep it brief and unhurried — a sentence or two, room to breathe.`;
    if (DEBUG_CUES) console.log("[Conductor] → Sending cue:", cue);
    instance.sendCommand({
      type: "send_message",
      data: { role: "system", text: cue, trigger_response: true },
    });
  } catch (err) {
    console.warn("[Conductor] sendCommand failed:", err.message);
  }
}

async function fetchBackendState() {
  const res = await fetch(STATE_URL);
  if (!res.ok) throw new Error(`/state returned ${res.status}`);
  return res.json();
}

async function recordProgress(beatName, stageNumber) {
  const body = {
    arguments: {
      phase: stageNumber,
      note: beatName,
      points: 1,
    },
  };
  const res = await fetch(RECORD_PROGRESS_URL, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!res.ok) {
    const text = await res.text().catch(() => "");
    throw new Error(`record_progress ${res.status}: ${text}`);
  }
  return res.json().catch(() => ({}));
}

/* ═══════════════════════════════════════════════════════════════════════ */

/**
 * useConductor
 *
 * @param {React.MutableRefObject} instanceRef — ref holding the SDK instance
 * @param {Function} onGhostUnlocked — called with ghost descriptor when a new ghost fires
 *
 * Returns flow state + action callbacks for the FlowRail component.
 */
export function useConductor({ instanceRef, onGhostUnlocked }) {
  const { beatIndex: savedIndex, queuedBeats: savedQueued, revealedTPs: savedTPs } = loadState();

  const [beatIndex, setBeatIndex] = useState(savedIndex);
  const [queuedBeats, setQueuedBeats] = useState(savedQueued); // beat ids not yet captured
  const revealedTPsRef = useRef(savedTPs);
  const [phase, setPhase] = useState(PHASE.IDLE);
  const [isCapturing, setIsCapturing] = useState(false);
  const [captureError, setCaptureError] = useState(null);
  const [backendState, setBackendState] = useState(null);

  const isFirstMountRef = useRef(true);

  const currentBeat = ALL_BEATS[beatIndex] ?? ALL_BEATS[TOTAL_BEATS - 1];
  const currentStage = STAGES.find((s) => s.id === currentBeat.stageId) ?? STAGES[0];
  const isFinished = beatIndex >= TOTAL_BEATS;

  // Persist whenever flow state changes
  useEffect(() => {
    saveState(beatIndex, queuedBeats, revealedTPsRef.current);
  }, [beatIndex, queuedBeats]);

  // ── ARRIVAL: fire once on mount ──────────────────────────────────────
  useEffect(() => {
    if (!isFirstMountRef.current) return;
    isFirstMountRef.current = false;

    const isReturning = savedIndex > 0 || savedQueued.length > 0;

    // Give the SDK a moment to connect before sending the arrival cue
    const delay = 2500;
    const timer = setTimeout(() => {
      if (isReturning) {
        const cue = RETURNING_CUE.replace("{beatName}", ALL_BEATS[savedIndex]?.name ?? "where we left off");
        sendCue(instanceRef, cue);
      } else {
        sendCue(instanceRef, FIRST_TIMER_CUE);
      }
    }, delay);

    return () => clearTimeout(timer);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  // ── Load /state on mount (for backend state display only) ────────────
  useEffect(() => {
    fetchBackendState()
      .then(setBackendState)
      .catch((err) => console.warn("[Conductor] Initial /state fetch failed:", err.message));
  }, []);

  /* Fire a turning-point reveal exactly once, the first time the writer
     arrives at a TP beat. Marks the TP as revealed in localStorage so
     navigating back doesn't re-fire. */
  const fireTurnRevealIfNeeded = useCallback(
    (beat) => {
      const reveal = TP_REVEAL_MAP[beat.id];
      if (!reveal) return;
      if (revealedTPsRef.current.has(beat.id)) return;
      revealedTPsRef.current.add(beat.id);
      saveState(beatIndex, queuedBeats, revealedTPsRef.current);
      if (DEBUG_CUES) console.log("[Conductor] Firing reveal:", reveal.title);
      // Send a shiver cue so Vesper reacts in-character, then open the modal
      sendCue(instanceRef, SHIVER_CUE);
      onGhostUnlocked?.({ title: reveal.title });
    },
    [beatIndex, queuedBeats, instanceRef, onGhostUnlocked]
  );

  // ── Frame the current beat (send Vesper her nudge + check for TP) ──
  const frameBeat = useCallback(
    (index) => {
      const beat = ALL_BEATS[index];
      if (!beat) return;
      setPhase(PHASE.FRAMING);
      sendCue(instanceRef, beat.vesperCue);
      // Fire any turning-point reveal that applies to this beat
      fireTurnRevealIfNeeded(beat);
      // After a short delay, transition to brainstorming (conversation is live)
      setTimeout(() => setPhase(PHASE.BRAINSTORMING), 800);
    },
    [instanceRef, fireTurnRevealIfNeeded]
  );

  // ── Crystallize: mark the beat as landed ────────────────────────────
  const crystallize = useCallback(() => {
    setPhase(PHASE.CRYSTALLIZED);
  }, []);

  // ── CONTINUE: advance beat without capturing ─────────────────────────
  const handleContinue = useCallback(() => {
    const beat = ALL_BEATS[beatIndex];
    if (!beat) return;

    // Queue this beat as "broken but not yet captured"
    setQueuedBeats((prev) => {
      const next = prev.includes(beat.id) ? prev : [...prev, beat.id];
      return next;
    });

    const nextIndex = beatIndex + 1;
    if (nextIndex < TOTAL_BEATS) {
      setBeatIndex(nextIndex);
      setPhase(PHASE.IDLE);
      // Frame the next beat immediately
      setTimeout(() => frameBeat(nextIndex), 400);
    } else {
      setBeatIndex(TOTAL_BEATS); // finished
      setPhase(PHASE.IDLE);
    }
  }, [beatIndex, frameBeat]);

  // ── CAPTURE: record all queued beats + current, then advance ─────────
  const handleCapture = useCallback(async () => {
    const beat = ALL_BEATS[beatIndex];
    if (!beat) return;

    setIsCapturing(true);
    setCaptureError(null);

    // Collect everything to capture: queued + current
    const toCapture = [...queuedBeats];
    if (!toCapture.includes(beat.id)) toCapture.push(beat.id);

    try {
      // Record each beat sequentially (avoid race conditions on points)
      for (const beatId of toCapture) {
        const b = ALL_BEATS.find((x) => x.id === beatId);
        if (!b) continue;
        if (DEBUG_CUES) console.log("[Conductor] Recording:", b.name, "stage:", b.stage);
        await recordProgress(b.name, b.stage);
      }

      // Clear the queue
      setQueuedBeats([]);

      // Advance to next beat
      const nextIndex = beatIndex + 1;
      if (nextIndex < TOTAL_BEATS) {
        setBeatIndex(nextIndex);
        setPhase(PHASE.IDLE);
        // Frame the next beat (turning-point reveal fires inside frameBeat if applicable)
        setTimeout(() => frameBeat(nextIndex), 600);
      } else {
        setBeatIndex(TOTAL_BEATS);
        setPhase(PHASE.IDLE);
      }
    } catch (err) {
      console.error("[Conductor] Capture failed:", err.message);
      setCaptureError("Couldn't reach the manor. Progress not recorded — try again.");
    } finally {
      setIsCapturing(false);
    }
  }, [beatIndex, queuedBeats, frameBeat]);

  // ── Start the beat loop for the current beat ─────────────────────────
  const startBeat = useCallback(() => {
    frameBeat(beatIndex);
  }, [beatIndex, frameBeat]);

  // ── onData handler (pass to SDK init to observe conversation events) ──
  const handleSdkData = useCallback((data) => {
    if (!DEBUG_CUES) return;
    console.log("[Conductor/onData]", JSON.stringify(data, null, 2));
  }, []);

  return {
    // State
    currentBeat,
    currentStage,
    beatIndex,
    totalBeats: TOTAL_BEATS,
    phase,
    queuedBeats,
    isCapturing,
    captureError,
    backendState,
    isFinished,
    // Actions
    startBeat,
    crystallize,
    handleContinue,
    handleCapture,
    handleSdkData,
  };
}
