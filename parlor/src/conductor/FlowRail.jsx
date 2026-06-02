/**
 * FlowRail — Journal Page
 *
 * The current beat and stage, written into a journal page that's
 * already styled by the .pf-journal wrapper. Progress is a thin
 * gold ribbon running down the journal's left edge (CSS var
 * --fr-progress feeds the parent .pf-journal::before gradient).
 *
 * STAGE LAYOUT:
 *   header      → eyebrow + stage name + beat name + counter
 *   ribbon      → thin progress fill (driven by --fr-progress)
 *   queue       → "n beats ready to capture" note
 *   actions     → phase-specific buttons
 *   error       → capture errors
 *
 * PHASE → UI map:
 *   idle           → Begin
 *   framing        → "Vesper is orienting…"
 *   brainstorming  → Mark as landed / Keep going / Capture in Library
 *   crystallized   → Keep going / Capture in Library (highlighted)
 *   finished       → completion message
 */
import { PHASE } from "./useConductor.js";
import "./FlowRail.css";

export default function FlowRail({
  currentBeat,
  currentStage,
  beatIndex,
  totalBeats,
  phase,
  queuedBeats,
  isCapturing,
  captureError,
  isFinished,
  onStart,
  onContinue,
  onCapture,
  onCrystallize,
}) {
  const beatName = currentBeat?.name ?? "—";
  const stageName = currentStage?.name ?? "—";
  const stageNumber = currentStage?.number ?? "—";
  const beatNumber = Math.min(beatIndex + 1, totalBeats);
  const pendingCount = queuedBeats?.length ?? 0;
  const progressPct = isFinished
    ? 100
    : totalBeats > 0
    ? Math.round((beatIndex / totalBeats) * 100)
    : 0;

  // Hand the parent .pf-journal the fill % via CSS variable
  const journalStyle = { "--fr-progress": `${progressPct}%` };

  return (
    <div className="fr-journal" style={journalStyle} aria-label="Story beat journal">

      {/* ── Header: stage + beat + counter ── */}
      <div
        className="fr-header"
        title="Your Monster Method beat sheet. You work one beat at a time with Vesper, then save each one to the Library."
      >
        <p className="fr-eyebrow">The Journal</p>
        <div className="fr-stage-line">
          <span className="fr-stage-num">Stage {stageNumber}</span>
          <span className="fr-stage-name">{stageName}</span>
        </div>
        <div className="fr-beat-line">
          <span className="fr-beat-name">{beatName}</span>
          <span className="fr-beat-counter">
            {isFinished ? "Complete" : `${beatNumber} / ${totalBeats}`}
          </span>
        </div>
      </div>

      {/* ── Pending queue note ── */}
      {pendingCount > 0 && (
        <p className="fr-queue-note" aria-live="polite">
          {pendingCount} beat{pendingCount === 1 ? "" : "s"} ready to capture
        </p>
      )}

      {/* ── Phase-specific UI ── */}
      {isFinished ? (
        <div className="fr-finished">
          <p>The beat sheet is complete.</p>
          <p className="fr-finished-sub">The manor remembers everything.</p>
        </div>
      ) : (
        <div className="fr-actions">

          {phase === PHASE.IDLE && (
            <button
              className="fr-btn fr-btn-start"
              onClick={onStart}
              aria-label={`Begin beat: ${beatName}`}
              title="Start this beat — Vesper will frame what it's for and guide you through it."
            >
              Begin this beat
            </button>
          )}

          {phase === PHASE.FRAMING && (
            <p className="fr-status-line" aria-live="polite">
              Vesper is orienting…
            </p>
          )}

          {(phase === PHASE.BRAINSTORMING || phase === PHASE.CRYSTALLIZED) && (
            <>
              {phase === PHASE.BRAINSTORMING && (
                <button
                  className="fr-btn fr-btn-ghost"
                  onClick={onCrystallize}
                  aria-label="Mark this beat as landed"
                  title="Tell Vesper you've got this beat figured out."
                >
                  Mark as landed
                </button>
              )}

              <button
                className="fr-btn fr-btn-continue"
                onClick={onContinue}
                disabled={isCapturing}
                aria-label="Continue to next beat without capturing"
                title="Move on to the next beat now. Beats you pass are saved together the next time you capture."
              >
                Keep going
              </button>

              <button
                className={`fr-btn fr-btn-capture ${phase === PHASE.CRYSTALLIZED ? "fr-btn-capture--highlight" : ""}`}
                onClick={onCapture}
                disabled={isCapturing}
                aria-label={
                  pendingCount > 0
                    ? `Capture ${pendingCount + 1} beats in the Library`
                    : "Capture this beat in the Library"
                }
                title="Record your progress, then write this beat into your beat sheet over in the Library (opens in a new tab)."
              >
                {isCapturing
                  ? "Recording…"
                  : pendingCount > 0
                  ? `Capture in Library (${pendingCount + 1})`
                  : "Capture in Library"}
              </button>
            </>
          )}
        </div>
      )}

      {captureError && (
        <p className="fr-error" role="alert">
          {captureError}
        </p>
      )}
    </div>
  );
}
