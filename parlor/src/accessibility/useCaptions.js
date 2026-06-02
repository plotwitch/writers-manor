/**
 * useCaptions — accessibility caption + transcript state
 *
 * Taps the SDK's onData stream (same channel the conductor listens on) and
 * extracts spoken text so we can SHOW it:
 *   - Vesper's speech (live streaming + completed lines) → captions
 *   - The user's recognized speech → transcript echo
 *   - Typed user messages → pushUserText()
 *
 * The exact onData payload shape isn't fully documented, so the parser is
 * deliberately tolerant: it looks for {role, action, content} at several
 * nesting depths. Confirm real shapes via the conductor's DEBUG_CUES logging
 * in a live session and tighten if needed.
 */

import { useState, useCallback, useRef } from "react";

const MAX_LINES = 8;

/** Pull {role, action, content} out of whatever shape onData hands us. */
function extract(data) {
  if (!data || typeof data !== "object") return {};
  let m = data;
  if (data.data?.message && typeof data.data.message === "object") m = data.data.message;
  else if (data.message && typeof data.message === "object") m = data.message;
  else if (data.data && (data.data.role || data.data.content || data.data.text)) m = data.data;

  const role = String(m.role ?? data.role ?? "").toLowerCase();
  const action = String(m.action ?? data.action ?? "").toLowerCase();
  const content = m.content ?? m.text ?? data.content ?? "";
  return { role, action, content };
}

export function useCaptions() {
  const [lines, setLines] = useState([]);      // [{ who: "vesper"|"you", text }]
  const [live, setLive] = useState("");         // Vesper's in-progress (streaming) line
  const liveRef = useRef("");

  const pushLine = useCallback((who, text) => {
    const t = (text ?? "").trim();
    if (!t) return;
    setLines((prev) => {
      const last = prev[prev.length - 1];
      // skip an identical back-to-back line (guards against any echo double-fire)
      if (last && last.who === who && last.text === t) return prev;
      return [...prev, { who, text: t }].slice(-MAX_LINES);
    });
  }, []);

  /** Pass this to the SDK's onData (alongside the conductor's handler). */
  const handleData = useCallback((data) => {
    const { role, action, content } = extract(data);
    if (!role) return;

    if (role === "assistant") {
      if (action === "delta" && content) {
        liveRef.current += content;
        setLive(liveRef.current);
      } else if (action === "completed") {
        const final = (content || liveRef.current || "").trim();
        liveRef.current = "";
        setLive("");
        if (final) pushLine("vesper", final);
      }
    } else if (role === "user" && action === "completed" && content) {
      pushLine("you", content);
    }
  }, [pushLine]);

  /** Echo a typed user message into the transcript immediately. */
  const pushUserText = useCallback((text) => pushLine("you", text), [pushLine]);

  return { lines, live, handleData, pushUserText };
}
