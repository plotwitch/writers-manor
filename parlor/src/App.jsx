/**
 * Vesper Manor — The Parlor
 * Voice-first AI writing companion (Napster Omniagent hackathon build)
 *
 * Layout (June 1, 2026 evening — 2D pivot):
 *   - Generated 2D parlor image fills the viewport (no 3D, no R3F).
 *   - Vesper is an HTML overlay at the chair (the "rectangle" — accepted).
 *   - Four HTML furniture pieces (letter, journal, candelabra, brass
 *     plate) overlay the parlor as floating objects with parchment
 *     backgrounds for readability.
 *   - CSS-only translucent dust motes drift in front of the image.
 *   - The Conductor runs the Monster Method beat loop and steers
 *     Vesper via system cues. Ghost reveals fire on stage milestones.
 *
 * The image is /parlor/parlor-bg.png — a generated gothic Victorian
 * study with no people, optional hidden ghost near the window.
 */

import { useEffect, useRef, useState, useCallback } from "react";
import NapsterCompanionApiSdk from "@touchcastllc/napster-companion-api";
import "@touchcastllc/napster-companion-api/styles";
import { Analytics } from "@vercel/analytics/react";

import "./components/ParlorAtmosphere.css"; // shared :root tokens + ghost modal + fallback styles (Hermes dropped this import)
import "./components/ParlorFurniture.css";
import "./components/ParlorScene2D.css";
import GamePanel from "./components/GamePanel.jsx";
import GhostModal from "./components/GhostModal.jsx";
import LibraryDoor from "./components/LibraryDoor.jsx";
import FlowRail from "./conductor/FlowRail.jsx";
import { useConductor } from "./conductor/useConductor.js";
import { useCaptions } from "./accessibility/useCaptions.js";
import AccessibilityLayer from "./accessibility/AccessibilityLayer.jsx";

/* ── SDK init ───────────────────────────────────────── */
async function initNapsterSDK({ container, agentId, onStatus, onData }) {
  onStatus("connecting");

  const tokenRes = await fetch("/token");
  if (!tokenRes.ok) throw new Error(`Token server returned ${tokenRes.status}`);
  const { token } = await tokenRes.json();

  const instance = await NapsterCompanionApiSdk.init(token, {
    agentId,
    mountContainer: container,
    position: "center",
    features: {
      controls:        { enabled: true },
      disclaimer:      { enabled: false },
      inactiveTimeout: { enabled: false },
      showSDKLoader:   { enabled: false },
    },
    providerConfig: { useGreenVideo: true },
    avatarStyle: { view: "full" },
    onReady: () => onStatus("ready"),
    onError: (err) => {
      console.error("SDK Error:", err);
      onStatus("error");
    },
    onData,
  });

  onStatus("connected");
  return instance;
}

/* ── Status label text ─────────────────────────────── */
const STATUS_TEXT = {
  loading:    "The door creaks open…",
  connecting: "The parlor is stirring…",
  connected:  "She watches. Speak when ready.",
  ready:      "She watches. Speak when ready.",
  error:      "The connection faltered. Refresh to try again.",
  fallback:   "Avatar unavailable — voice connection only.",
};

const AGENT_ID = "01def8aa-56ff-41d0-93eb-7bbc167ff16e";

/* ── CSS-only dust motes (translucent, drifting) ───── */
function DustMotes() {
  // 20 motes, fixed positions, slow drift via CSS animation
  const motes = Array.from({ length: 20 }).map((_, i) => ({
    left: `${5 + (i * 4.7) % 90}%`,
    top: `${10 + (i * 7.3) % 80}%`,
    delay: `${(i * 0.4) % 6}s`,
    duration: `${8 + (i % 5) * 2}s`,
    size: 2 + (i % 4),
  }));
  return (
    <div className="ps2d-motes" aria-hidden="true">
      {motes.map((m, i) => (
        <span
          key={i}
          className="ps2d-mote"
          style={{
            left: m.left,
            top: m.top,
            width: `${m.size}px`,
            height: `${m.size}px`,
            animationDelay: m.delay,
            animationDuration: m.duration,
          }}
        />
      ))}
    </div>
  );
}

/* ═══════════════════════════════════════════════════ */
export default function App() {
  const containerRef = useRef(null);
  const instanceRef  = useRef(null);
  const [sdkStatus,  setSdkStatus]  = useState("loading");
  const [pendingGhost, setPendingGhost] = useState(null);

  const handleGhostUnlocked = useCallback((ghost) => {
    setPendingGhost(ghost);
  }, []);

  const dismissGhost = useCallback(() => {
    setPendingGhost(null);
  }, []);

  const conductor = useConductor({ instanceRef, onGhostUnlocked: handleGhostUnlocked });
  const captions = useCaptions();
  const [captionsOn, setCaptionsOn] = useState(false);

  const sendUserText = useCallback((text) => {
    const inst = instanceRef.current;
    if (!inst) return false;
    try {
      inst.sendCommand({ type: "send_message", data: { role: "user", text, trigger_response: true } });
      return true;
    } catch (err) {
      console.warn("sendUserText failed:", err.message);
      return false;
    }
  }, []);

  useEffect(() => {
    let destroyed = false;

    async function init() {
      try {
        const sdk = await initNapsterSDK({
          container: containerRef.current,
          agentId:   AGENT_ID,
          onStatus:  (s) => { if (!destroyed) setSdkStatus(s); },
          onData:    (d) => { conductor.handleSdkData(d); captions.handleData(d); },
        });
        if (!destroyed) {
          instanceRef.current = sdk;
        } else {
          sdk.destroy?.();
        }
      } catch (err) {
        console.warn("Napster SDK init failed — showing fallback avatar:", err.message);
        if (!destroyed) setSdkStatus("fallback");
      }
    }

    init();

    return () => {
      destroyed = true;
      instanceRef.current?.destroy?.();
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const sdkFailed = sdkStatus === "error" || sdkStatus === "fallback";

  return (
    <>
      {/* ── The 2D parlor scene ────────────────────────── */}
      <div className="ps2d-scene" role="presentation">
        <div className="ps2d-bg" aria-hidden="true" />
        <div className="ps2d-vignette" aria-hidden="true" />
        <DustMotes />

        {/* Vesper's video overlay — sits on the chair in the image */}
        <div
          className="vesper-video-source"
          style={{
            visibility: sdkFailed || sdkStatus === "ready" || sdkStatus === "connected"
              ? "visible" : "hidden",
          }}
          aria-hidden={sdkFailed || sdkStatus === "ready" || sdkStatus === "connected" ? false : true}
        >
          <div
            ref={containerRef}
            className="vesper-sdk-mount"
            style={sdkFailed ? { display: "none" } : undefined}
          />
          {sdkFailed && (
            <div className="vesper-fallback" aria-label="Vesper avatar placeholder">
              <div className="vesper-fallback-frame" aria-hidden="true" />
              <p className="vesper-fallback-label">Vesper Blackwood</p>
            </div>
          )}
        </div>

        {/* Furniture overlay */}
        <div className="ps2d-ui" role="region" aria-label="Parlor controls">
          {/* Letter — top-right */}
          <div className="pf-letter pf-letter--status" role="status" aria-live="polite">
            <p className="pf-eyebrow">The Writer's Manor</p>
            <h1 className="pf-letter-title">The Parlor</h1>
            <p className="pf-letter-subtitle">Where stories begin to breathe.</p>
            <div className="pf-letter-statusline">
              <span className={`pf-status-dot pf-status-${sdkStatus}`} aria-hidden="true" />
              <span className="pf-status-text">
                {STATUS_TEXT[sdkStatus] ?? sdkStatus}
              </span>
            </div>
          </div>

          {/* Journal — bottom-left */}
          <div className="pf-journal">
            <FlowRail
              currentBeat={conductor.currentBeat}
              currentStage={conductor.currentStage}
              beatIndex={conductor.beatIndex}
              totalBeats={conductor.totalBeats}
              phase={conductor.phase}
              queuedBeats={conductor.queuedBeats}
              isCapturing={conductor.isCapturing}
              captureError={conductor.captureError}
              isFinished={conductor.isFinished}
              onStart={conductor.startBeat}
              onContinue={conductor.handleContinue}
              onCapture={conductor.handleCapture}
              onCrystallize={conductor.crystallize}
            />
          </div>

          {/* Candelabra — bottom-right */}
          <div className="pf-candelabra">
            <GamePanel onGhostUnlocked={handleGhostUnlocked} />
          </div>

          {/* Brass plate — bottom-center */}
          <div className="pf-brass-plate">
            <LibraryDoor />
          </div>
        </div>
      </div>

      {/* ── Accessibility: captions + text input (floating) ── */}
      <AccessibilityLayer
        captionsOn={captionsOn}
        onToggleCaptions={() => setCaptionsOn((v) => !v)}
        lines={captions.lines}
        live={captions.live}
        onSendText={sendUserText}
        sdkReady={sdkStatus === "ready" || sdkStatus === "connected"}
      />

      {/* ── Ghost reveal modal (overlays the parlor) ── */}
      {pendingGhost && (
        <GhostModal ghost={pendingGhost} onClose={dismissGhost} />
      )}

      {/* ── Vercel Web Analytics ── */}
      <Analytics />
    </>
  );
}
