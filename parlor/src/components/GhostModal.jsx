/**
 * GhostModal — Atmospheric Ghost Reveal
 *
 * Upgraded to show an atmospheric image + scrolling lore text.
 *
 * ══ HOW TASHA SWAPS IN REAL CONTENT ══════════════════════════════════
 *
 * 1. GHOST DATA: Edit the GHOST_REVEALS object below.
 *    Each key matches the reveal title sent by the conductor
 *    (see useConductor.js → TP_REVEAL_MAP).
 *    Each value has:
 *      - image:   path to an image file in /public (e.g. "/ghosts/ghost-1.jpeg")
 *      - eyebrow: small all-caps line above the title
 *      - lore:    array of paragraph strings (the scrolling text).
 *
 * 2. TRIGGER ORDER:
 *    The 5 reveals fire at the 5 Monster Method Turning Points:
 *      1. The First Whisper   — TP1
 *      2. First Contact       — TP2 (the "first scare")
 *      3. The Midpoint        — TP3
 *      4. The Dark Night      — TP4
 *      5. The Final Image     — TP5 (the ending)
 *    For the demo we only run through TP1 + TP2; the rest are written
 *    for the full story arc.
 *
 * 3. PLACEHOLDER IMAGE: the CSS draws a dark gradient if `image` is null.
 *
 * ═════════════════════════════════════════════════════════════════════
 */

/* ── Ghost reveal data — TASHA × MATTHEW, 2026-06-01 ─────────────────
   Keys must match the titles sent by useConductor.js → TP_REVEAL_MAP.
   ─────────────────────────────────────────────────────────────────── */
const GHOST_REVEALS = {

  /* ── Reveal 1: TP1 — the writer has reached the first pivot ── */
  "The First Whisper": {
    image: "/ghosts/ghost-1.jpeg",
    eyebrow: "Stage I Complete — The Warning That Goes Unheeded",
    lore: [
      "She had not lit the candles.",
      "Vesper stood in the doorway of the Parlor and counted the flames on the desk. Four. Two on the brass stands, one on the writing-table, one smaller votive she did not remember bringing up from the cellar. They burned steady, in a room that had not been opened since the previous evening.",
      "The typewriter was warm.",
      "She did not touch it, but the warmth was there, the way a kettle is warm after the water has been poured. The roller had been turned — a quarter-turn, no more. She could see it by the angle of the keys. And there, threaded through the platen, was a single sheet of paper. The first line of it read:",
      "D O   N O T —",
      "The hyphen was the end. Below it, the typewriter's ribbon had run out of ink at exactly the moment the words broke. The letters after the hyphen were not smudged or faded. They were absent, as though the machine had not yet decided what to say next.",
      "Vesper reached for the carriage return. Her hand stopped. She stood very still, listening. The house was quiet the way it always was after dark. The heating pipes were not ticking. The clock in the hall had been silent for some time — she could not remember winding it. There was no sound in the Parlor except the sound of four flames, burning in a room no one had lit.",
      "She drew the sheet from the platen and folded it once. She set it on the corner of the desk where she kept letters she would answer in the morning, then she went out and closed the door behind her.",
      "She did not blow the candles out.",
    ],
  },

  /* ── Reveal 2: TP2 — first contact with the monster ── */
  "First Contact": {
    image: "/ghosts/ghost-2.jpeg",
    eyebrow: "Stage II Complete — First Contact with the Monster",
    lore: [
      "It was on the second evening that she found the door.",
      "Vesper had been in the Library since the small hours, working through a chapter that would not lie flat on the page. The candles had burned down to stubs; the tea had gone cold; the rain had started, then stopped, then started again. She stood to stretch, and the chair she pushed back struck the wall in a way she had not heard it strike before — a sound with a bell at the end of it, as though the wall were thinner than she had thought.",
      "There was, in the panelling behind the chair, a seam she had not seen in three years of working in this room.",
      "She pressed it. The panelling gave. A door, narrow, the height of a person standing at attention. The wood was not the Library's oak. It was a different wood — older, or simply more tired, the colour of a thing left in water.",
      "Vesper stepped through.",
      "The room beyond was a small study. A desk, identical to her own. A chair, identical to her own. A typewriter — the same model, the same year, the keys the same shade of yellowing ivory. And on the desk, weighted at the corners by two uncut crystals, a single sheet of paper in a hand she knew better than her own.",
      "The first line read: I am writing to the writer who will come after me, in the hope that she will recognize —",
      "The second line was crossed out, in three different inks, the way a draft is crossed out when the writer cannot make the sentence land.",
      "Vesper read the third line. It was her own name.",
      "She closed the door. She did not lock it. She went back to the Library and sat down at her desk and read the same chapter over again and did not, that night, go upstairs.",
    ],
  },

  /* ── Reveal 3: TP3 — the midpoint, the no-return ── */
  "The Midpoint": {
    image: "/ghosts/ghost-3.jpeg",
    eyebrow: "Stage III Complete — The Point of No Return",
    lore: [
      "The corridor on the third floor was longer than she had remembered.",
      "Vesper had walked it a thousand times, since the first night she had woken in the house and found her way to the linen cupboard and from there to the rooms that called themselves rooms. She knew the count of the doors. Eleven. She had counted them again, this morning, to be sure. Eleven.",
      "There were thirteen, this evening.",
      "She stood at the landing and looked down the long runner and counted again. Thirteen. The two extra doors were set into the wall on the left, between the third and fourth of the original doors, and they were not new — they were old. They were as old as the house. The wallpaper that lapped over their frames was the same pattern as the wallpaper on the wall around them, and the brass knobs were the same brass as the other knobs, and yet she had not, until tonight, seen them.",
      "She did not open them. She walked the corridor at the same pace she had been walking it, and she passed the two extra doors, and the runner under her feet was the same runner, and the gas brackets were burning the same gas, and at the end of the corridor she turned the corner and went down the back stairs to the kitchen and put the kettle on, and she did not think about the doors.",
      "She did not think about them. She thought about the tea.",
      "That night, in the dark, before she slept, the thought came — the corridor is the same length it has always been — and she turned it over in her mind, the way one turns over a stone, and saw that the thought was true, and saw that the truth of it was the wrong shape, and lay awake for a long time after the house had finished its settling.",
    ],
  },

  /* ── Reveal 4: TP4 — the dark night of the soul ── */
  "The Dark Night": {
    image: "/ghosts/ghost-5.jpeg",
    eyebrow: "Stage IV Complete — The Black Moment",
    lore: [
      "The portrait in the second-floor gallery had been covered.",
      "Vesper had not seen it covered. She had not seen anyone in the house, in all the months of her residence, except the writer whose manuscript she had agreed to see, and the writer had gone three days ago, by the front door, with a bag over her shoulder, without saying goodbye. The house was empty in the way it had always been empty. There was no one to cover a portrait.",
      "But the portrait — the smaller one, at the second turning of the gallery, the one she had not looked at directly in some time — was covered. A sheet had been thrown over it the way a sheet is thrown over a piece of furniture that is not in use. The cloth was the colour of dust.",
      "She did not uncover it. She stood at the end of the gallery and looked at the shape of the cloth over the frame, and the shape was the shape of a portrait, and the frame was the size of the frame she had not looked at, and the cloth was weighted at the bottom corners by two small objects she could not, at this distance, identify.",
      "She went down the gallery and into her study and sat at the desk. She did not work. She turned the brass knob of the desk lamp and the lamp lit, and she sat under the lamp for a long time.",
      "When she went up, the cloth was off the portrait.",
      "The portrait was of a woman at a desk, writing. The desk was hers. The chair was hers. The dress was hers — or, the dress was the dress she was wearing, the night she had come to the house, the night she had first sat down in the Parlor and opened the manuscript and started the long work of teaching the writer what the writer would not, in the end, finish.",
      "The woman in the portrait was looking down at her page. She had not seen Vesper. She was writing.",
      "Vesper did not move. The gallery was quiet. Somewhere in the house, a clock she did not remember winding had begun, very softly, to strike.",
    ],
  },

  /* ── Reveal 5: TP5 — the true cost, the cycle continues ── */
  "The Final Image": {
    image: "/ghosts/ghost-6.jpeg",
    eyebrow: "The Final Image — The Cost Revealed",
    lore: [
      "The window in the west wing opened onto nothing.",
      "Vesper had stood at this window a hundred times. The grounds were her grounds, the way the house was her house — by long acquaintance, not by deed. The lawn ran down to the ha-ha, and the ha-ha ran down to the iron gate, and the iron gate gave onto the lane. She had walked the lane in the early mornings, when the mist was still in the dells.",
      "There was no lawn.",
      "There was no ha-ha, no gate, no lane. The window opened onto a darkness that was not the darkness of a country night — no stars, no moon, no suggestion of horizon. The glass was sound; the frame was sound; the sill was dusted, this morning, when she had passed it. The sill was inside the house.",
      "She set her hand on the frame. The wood was warm. She had not lit the lamp in this room for some weeks, but the wood was warm, and the glass, when she laid her palm against it, was warmer than the room.",
      "Vesper stood at the window for a long time. The dark did not change. The dark did not move. After a while — she could not have said how long — she became aware that she was waiting for the dark to do something. She watched the dark. The dark watched her back. The dark had been watching her for some time, she understood, longer than the morning, longer than the house.",
      "She closed the shutter. She crossed the room. She sat at the desk in the corner, where the typewriter had been waiting, as it always waited, and she put a sheet of paper in the platen and rolled it to the top, and she began, as she had begun a hundred times, to write.",
      "The first line of the new page read: There was a writer in a house, and the house was hers, and she was —",
      "Vesper stopped. She read the line again. She did not finish the sentence. She set her hands on the keys, and the keys were cool under her fingers, and the house was quiet around her, and the writer, somewhere in the house, was beginning again.",
      "She began again.",
    ],
  },
};

/** Fallback reveal used when the title isn't in GHOST_REVEALS yet */
const DEFAULT_REVEAL = {
  image: null,
  eyebrow: "A presence stirs in The Writer's Manor",
  lore: ["[Ghost reveal — lore TBD]"],
};

/* ═══════════════════════════════════════════════════════════════════ */

export default function GhostModal({ ghost, onClose }) {
  if (!ghost) return null;

  const reveal = GHOST_REVEALS[ghost.title] ?? DEFAULT_REVEAL;
  const title = ghost.title ?? "A New Ghost Awakens";
  const eyebrow = reveal.eyebrow ?? "A presence stirs in The Writer's Manor";
  const lore = Array.isArray(reveal.lore) ? reveal.lore : [reveal.lore ?? "[Ghost reveal — lore TBD]"];

  return (
    <div
      className="modal-backdrop"
      role="dialog"
      aria-modal="true"
      aria-labelledby="ghost-modal-title"
      onClick={(e) => {
        if (e.target === e.currentTarget) onClose();
      }}
    >
      <div className="ghost-modal ghost-modal--upgraded">

        {/* ── Atmospheric image ───────────────────────── */}
        <div className="ghost-modal-image-frame" aria-hidden="true">
          {reveal.image ? (
            <img
              src={reveal.image}
              alt=""
              className="ghost-modal-image"
              draggable="false"
            />
          ) : (
            /* CSS-drawn dark gradient placeholder */
            <div className="ghost-modal-image-placeholder" />
          )}
          {/* Fade gradient at bottom of image into modal body */}
          <div className="ghost-modal-image-fade" aria-hidden="true" />
        </div>

        {/* ── Modal body ──────────────────────────────── */}
        <div className="ghost-modal-body">
          <div className="modal-ornament" aria-hidden="true">❦</div>

          <p className="modal-ghost-eyebrow">{eyebrow}</p>

          <h2 className="modal-ghost-title" id="ghost-modal-title">
            {title}
          </h2>

          {/* Scrollable lore text */}
          <div
            className="modal-ghost-lore modal-ghost-lore--scrollable"
            role="region"
            aria-label="Ghost reveal text"
            tabIndex={0}
          >
            {lore.map((para, i) => (
              <p key={i}>{para}</p>
            ))}
          </div>

          <button
            className="modal-close-btn"
            onClick={onClose}
            aria-label="Dismiss ghost reveal"
          >
            Acknowledge &amp; Continue
          </button>
        </div>
      </div>
    </div>
  );
}
