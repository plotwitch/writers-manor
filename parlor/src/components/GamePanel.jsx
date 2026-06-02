/**
 * GamePanel — The Candelabra
 *
 * Six candles, one per Monster Method stage. Lit candles mean the writer
 * has passed that stage; the next-up candle is the one to focus on.
 * Below the candelabra: a single line showing current stage + points.
 *
 * Fetches /state every ~10s. Fires onGhostUnlocked(ghost) when the
 * ghosts_unlocked count grows.
 */
import { useEffect, useRef, useState, useCallback } from "react";
import { STAGES } from "../conductor/monsterMethod.js";
import "./GamePanel.css";

const POLL_INTERVAL_MS = 10_000;
const STATE_URL = "/state";
const TOTAL_STAGES = STAGES.length; // 6

// Tease the next reveal WITHOUT spoiling its name (and never show the raw
// backend "[PLACEHOLDER: …]" titles). Reveals themselves fire at the story's
// turning points; this is just an atmospheric nudge of how close the next is.
function nextGhostLabel(state) {
  const remaining = state?.next_ghost?.points_remaining;
  if (remaining == null) return "The manor is quiet… for now";
  if (remaining <= 0) return "A presence stirs…";
  return `A presence draws near — ${remaining} pt${remaining === 1 ? "" : "s"} away`;
}

export default function GamePanel({ onGhostUnlocked }) {
  const [state, setState] = useState(null);
  const [loadError, setLoadError] = useState(null);
  const [isRefreshing, setIsRefreshing] = useState(false);
  const prevGhostsRef = useRef(null);

  const fetchState = useCallback(async (manual = false) => {
    if (manual) setIsRefreshing(true);
    try {
      const res = await fetch(STATE_URL);
      if (!res.ok) throw new Error(`/state returned ${res.status}`);
      const data = await res.json();

      if (prevGhostsRef.current !== null && data.ghosts_unlocked > prevGhostsRef.current) {
        onGhostUnlocked?.(data.next_ghost ?? { title: "Unknown Presence" });
      }
      prevGhostsRef.current = data.ghosts_unlocked ?? 0;

      setState(data);
      setLoadError(null);
    } catch (err) {
      console.warn("GamePanel /state fetch failed:", err.message);
      setLoadError(err.message);
    } finally {
      if (manual) setIsRefreshing(false);
    }
  }, [onGhostUnlocked]);

  useEffect(() => {
    fetchState();
    const timer = setInterval(() => fetchState(), POLL_INTERVAL_MS);
    return () => clearInterval(timer);
  }, [fetchState]);

  const currentPhase = state?.monster_method_phase ?? 0;
  const unlockPoints = state?.unlock_points ?? 0;
  const ghostsCount = state?.ghosts_unlocked ?? 0;
  const currentStage = STAGES[Math.min(currentPhase, TOTAL_STAGES - 1)];

  return (
    <div
      className="gp-candelabra"
      title="Each candle is a stage of your story. Complete a stage and its candle lights — and something in the manor stirs awake."
    >
      <p className="gp-eyebrow">The Candelabra</p>

      {/* ── Six candles ── */}
      <div className="gp-candles" role="list" aria-label="Monster Method stage progress">
        {STAGES.map((stage, i) => {
          const stageNum = i + 1;
          // A candle is "lit" if the writer is at or past this stage.
          // Stage numbers in the data are 1-indexed; phase 0 = no stage yet.
          const isLit = currentPhase >= stageNum;
          const isCurrent = currentPhase === stageNum - 1 ||
            (currentPhase === 0 && stageNum === 1);
          return (
            <div
              key={stage.id}
              className={
                "gp-candle" +
                (isLit ? " gp-candle--lit" : "") +
                (isCurrent ? " gp-candle--current" : "")
              }
              role="listitem"
              aria-label={`${stage.name}${isLit ? " — completed" : isCurrent ? " — current" : " — pending"}`}
              title={stage.name}
            >
              <div className="gp-flame" aria-hidden="true">
                <div className="gp-flame-inner" />
                <div className="gp-flame-glow" />
              </div>
              <div className="gp-wick" aria-hidden="true" />
              <div className="gp-pillar" aria-hidden="true">
                <div className="gp-pillar-melt" />
              </div>
              <div className="gp-cup" aria-hidden="true" />
            </div>
          );
        })}
      </div>

      {/* ── Brass base / summary line ── */}
      <div className="gp-base">
        <div className="gp-stage-line">
          <span className="gp-stage-num">
            {currentPhase > 0 ? `Stage ${currentPhase}` : "Awaiting"}
          </span>
          <span className="gp-stage-name">
            {currentStage ? currentStage.name : "The manor waits"}
          </span>
        </div>
        <div className="gp-points-line">
          <span className="gp-points-value">{unlockPoints}</span>
          <span className="gp-points-unit">unlock pts</span>
          <span className="gp-ghost-count" title="Ghosts summoned">
            {ghostsCount} <span className="gp-ghost-glyph" aria-hidden="true">☽</span>
          </span>
        </div>
      </div>

      {/* ── Footer: refresh + ghost hint ── */}
      <div className="gp-footer">
        <p className="gp-next-ghost">
          {nextGhostLabel(state)}
        </p>
        <button
          className="gp-refresh"
          onClick={() => fetchState(true)}
          disabled={isRefreshing}
          aria-label="Refresh progress from manor"
        >
          {isRefreshing ? "…" : "↻"}
        </button>
      </div>

      {loadError && !state && (
        <p className="gp-error">Could not reach the manor.</p>
      )}
    </div>
  );
}
