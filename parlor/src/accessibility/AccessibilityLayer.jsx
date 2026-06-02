/**
 * AccessibilityLayer — captions + text input for the Parlor
 *
 * Independent controls (not a bundled "text mode"):
 *   - CC toggle: show/hide live captions of Vesper's speech
 *   - Text box: type to Vesper instead of (or alongside) speaking
 *
 * Floats at bottom-center, the way real captions do — independent of the
 * parlor's grid layout. Sits below the ghost modal in z-order.
 */

import { useState, useRef, useEffect } from "react";
import "./accessibility.css";

export default function AccessibilityLayer({
  captionsOn,
  onToggleCaptions,
  lines,
  live,
  onSendText,
  sdkReady,
}) {
  const [draft, setDraft] = useState("");
  const scrollRef = useRef(null);

  // keep captions scrolled to the newest line
  useEffect(() => {
    if (scrollRef.current) scrollRef.current.scrollTop = scrollRef.current.scrollHeight;
  }, [lines, live]);

  const submit = (e) => {
    e.preventDefault();
    const text = draft.trim();
    if (!text) return;
    const ok = onSendText(text);
    if (ok) setDraft("");
  };

  return (
    <div className="a11y-layer">
      {captionsOn && (lines.length > 0 || live) && (
        <div
          className="a11y-captions"
          ref={scrollRef}
          role="log"
          aria-live="polite"
          aria-label="Live captions"
        >
          {lines.map((l, i) => (
            <p key={i} className={`a11y-line a11y-line--${l.who}`}>
              <span className="a11y-who">{l.who === "vesper" ? "Vesper" : "You"}:</span>{" "}
              {l.text}
            </p>
          ))}
          {live && (
            <p className="a11y-line a11y-line--vesper a11y-line--live">
              <span className="a11y-who">Vesper:</span> {live}
            </p>
          )}
        </div>
      )}

      <div className="a11y-controls">
        <button
          type="button"
          className={`a11y-cc-btn ${captionsOn ? "is-on" : ""}`}
          onClick={onToggleCaptions}
          aria-pressed={captionsOn}
          aria-label={captionsOn ? "Turn captions off" : "Turn captions on"}
          title={captionsOn ? "Captions on" : "Captions off"}
        >
          CC
        </button>

        <form className="a11y-input-form" onSubmit={submit}>
          <input
            type="text"
            className="a11y-input"
            value={draft}
            onChange={(e) => setDraft(e.target.value)}
            placeholder={sdkReady ? "Type to Vesper…" : "Connecting to Vesper…"}
            disabled={!sdkReady}
            aria-label="Type a message to Vesper"
          />
          <button
            type="submit"
            className="a11y-send-btn"
            disabled={!sdkReady || !draft.trim()}
            aria-label="Send message"
          >
            Send
          </button>
        </form>
      </div>
    </div>
  );
}
