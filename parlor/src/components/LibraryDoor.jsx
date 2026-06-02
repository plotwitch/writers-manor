/**
 * LibraryDoor — The Brass Plate
 *
 * A small brass nameplate sitting at the bottom-center of the parlor scene.
 * Reads as an etched plate on the desk — a single line: "The Library".
 * Clicking opens the Monster Method app in a new tab.
 */
import "./LibraryDoor.css";

const LIBRARY_URL = "https://monster-method.tashadriver.com";

export default function LibraryDoor() {
  return (
    <a
      href={LIBRARY_URL}
      target="_blank"
      rel="noopener noreferrer"
      className="ld-plate"
      aria-label="Open the Library — the Monster Method app where you write your beats (opens in a new tab)"
      title="The Library is the Monster Method app, where you record and shape each beat of your story. It opens in a new browser tab — your Parlor stays open behind it."
    >
      <span className="ld-ornament" aria-hidden="true">❦</span>
      <span className="ld-text">
        <span className="ld-label">The Library</span>
        <span className="ld-sub">Write your beats · new tab</span>
      </span>
      <span className="ld-arrow" aria-hidden="true">↗</span>
    </a>
  );
}
