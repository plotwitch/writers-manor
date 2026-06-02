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
      aria-label="Enter the Library — Monster Method app (opens in new tab)"
      title="Open The Library in a new tab"
    >
      <span className="ld-ornament" aria-hidden="true">❦</span>
      <span className="ld-label">The Library</span>
      <span className="ld-arrow" aria-hidden="true">↗</span>
    </a>
  );
}
