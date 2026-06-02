/**
 * Monster Method Beat Sheet
 * Source: Driver's Monster Method (Tasha L. Driver)
 *
 * Structured as ordered stages, each with ordered beats.
 * To adjust beat names, purpose text, or cue wording: edit this file only.
 * The conductor reads this at runtime — no rebuild needed beyond a page refresh.
 *
 * SWAP ZONE — cue wording lives in each beat's `vesperCue` field.
 * Keep cues short (1-2 sentences). They are nudges layered on Vesper's persona,
 * not replacements for it. The conductor prefixes them with "[Flow] " automatically.
 */

export const STAGES = [
  {
    id: "stage-1",
    number: 1,
    name: "The Setup",
    coverage: "First 10% of story",
    ghostLabel: "Ghost 1 — The First Whisper",
    beats: [
      {
        id: "beat-opening-image",
        name: "Opening Scene / Hook / Image",
        purpose: "A snapshot of the MC and their world — the very first thing a reader sees.",
        timing: "0–1%",
        stage: 1,
        stageId: "stage-1",
        vesperCue:
          "Current beat: 'Opening Scene / Hook / Image' — the snapshot of your hero's world before the first crack. Guide the writer to paint it in one vivid moment, then offer to bank it in the Library or keep going.",
      },
      {
        id: "beat-exploration",
        name: "Exploration",
        purpose: "The MC's status quo life and all its flaws — show what life looks like before transformation.",
        timing: "1–10%",
        stage: 1,
        stageId: "stage-1",
        vesperCue:
          "Current beat: 'Exploration' — the MC's ordinary world and its cracks. Help the writer surface what's broken in their hero's daily life before everything changes.",
      },
      {
        id: "beat-players",
        name: "Putting the Players into Action",
        purpose: "Introduce the most important characters in the MC's primary internal conflict.",
        timing: "1–5%",
        stage: 1,
        stageId: "stage-1",
        vesperCue:
          "Current beat: 'Putting the Players into Action' — introducing the characters who embody the MC's internal conflict. Help the writer name who belongs in this opening and why.",
      },
      {
        id: "beat-theme-stated",
        name: "Theme Stated",
        purpose: "A statement hinting at the MC's arc — usually from another character, not the MC.",
        timing: "~5%",
        stage: 1,
        stageId: "stage-1",
        vesperCue:
          "Current beat: 'Theme Stated' — a line (not from the MC) that quietly names what the hero must learn. Help the writer find that line.",
      },
      {
        id: "beat-tp1",
        name: "Turning Point #1",
        purpose: "The Argument — warning, debate, stakes, and the first glimpse of the Monster.",
        timing: "~10%",
        stage: 1,
        stageId: "stage-1",
        vesperCue:
          "Current beat: 'Turning Point #1' — the warning that goes unheeded, the debate, the stakes, and the first hint of the monster. Help the writer land all four in one pivot.",
      },
    ],
  },
  {
    id: "stage-2",
    number: 2,
    name: "A New Situation",
    coverage: "10–25%",
    ghostLabel: "Ghost 2",
    beats: [
      {
        id: "beat-first-doorway",
        name: "The Path / The First Doorway",
        purpose: "Characters make a choice that inadvertently isolates them or puts them on a path straight to the monster.",
        timing: "~10%",
        stage: 2,
        stageId: "stage-2",
        vesperCue:
          "Current beat: 'The First Doorway' — the choice that locks the characters onto a collision course with the monster, whether they know it or not. Help the writer find that choice.",
      },
      {
        id: "beat-inciting-incident",
        name: "Inciting Incident / Catalyst",
        purpose: "The event that catapults the MC into a new world or way of thinking — an ACTION beat big enough that there's no returning to the status quo.",
        timing: "~10%",
        stage: 2,
        stageId: "stage-2",
        vesperCue:
          "Current beat: 'Inciting Incident / Catalyst' — the action that kicks the door off its hinges. It must be big enough that going back is impossible. Help the writer find their catalyst.",
      },
      {
        id: "beat-tp2",
        name: "Turning Point #2 — First Contact with the Monster",
        purpose: "Initial contact with the monster — characters may not yet grasp the full threat.",
        timing: "~20%",
        stage: 2,
        stageId: "stage-2",
        vesperCue:
          "Current beat: 'First Contact with the Monster' — the characters brush up against the threat for the first time, but may not yet understand it. Help the writer stage that first chill.",
      },
      {
        id: "beat-break-into-2",
        name: "Break Into 2",
        purpose: "The MC accepts the call to action — a decisive ACTION beat separating the status quo from the upside-down world.",
        timing: "~20–25%",
        stage: 2,
        stageId: "stage-2",
        vesperCue:
          "Current beat: 'Break Into 2' — the MC steps through the door. This is a decisive action beat: they leave comfort behind. Help the writer make it feel irreversible.",
      },
    ],
  },
  {
    id: "stage-3",
    number: 3,
    name: "Progress",
    coverage: "20/25% to ~50%",
    ghostLabel: "Ghost 3",
    beats: [
      {
        id: "beat-new-world",
        name: "Into the New World",
        purpose: "A moment for the MC to experience awe, wonder, inspiration, or questioning of why they were so rigid.",
        timing: "~25%",
        stage: 3,
        stageId: "stage-3",
        vesperCue:
          "Current beat: 'Into the New World' — the MC's first breath in the upside-down. Awe, wonder, or creeping dread. Help the writer capture that first impression of the strange new terrain.",
      },
      {
        id: "beat-b-story",
        name: "B Story Introduced",
        purpose: "A new character (often a love interest) who will help the hero learn the theme.",
        timing: "~25%",
        stage: 3,
        stageId: "stage-3",
        vesperCue:
          "Current beat: 'B Story Introduced' — the character who carries the theme and changes the MC from within. Help the writer find who that is and how they enter.",
      },
      {
        id: "beat-fun-and-games",
        name: "Fun and Games: The Hook / The Premise",
        purpose: "The MC in the new world — loving it or hating it, succeeding or floundering. The promise of the premise playing out.",
        timing: "25–45%",
        stage: 3,
        stageId: "stage-3",
        vesperCue:
          "Current beat: 'Fun and Games' — the promise of your premise kept. The MC is in the new world and the story is doing what it said it would do. Help the writer map the key scenes here.",
      },
      {
        id: "beat-shit-gets-real",
        name: "Shit Gets Real (First Pinch Point / Antagonist Attack)",
        purpose: "Fun and games culminate in false safety — then the characters realize they're in real danger. First death, disappearance, or truly spooky activity begins.",
        timing: "~45–50%",
        stage: 3,
        stageId: "stage-3",
        vesperCue:
          "Current beat: 'Shit Gets Real' — the false safety shatters. Help the writer land the moment where the characters (and reader) realize the threat is genuinely inescapable.",
      },
    ],
  },
  {
    id: "stage-4",
    number: 4,
    name: "Complications / Higher Stakes",
    coverage: "50–75%",
    ghostLabel: "Ghost 4 (Darkest)",
    beats: [
      {
        id: "beat-tp3",
        name: "Turning Point #3 — Midpoint / Point of No Return",
        purpose: "The exact midpoint — the pivot from reaction to action, or the moment of no return.",
        timing: "50%",
        stage: 4,
        stageId: "stage-4",
        vesperCue:
          "Current beat: 'Midpoint / Point of No Return' — the pivot. Everything after this is changed. Help the writer find the scene that marks the true halfway point.",
      },
      {
        id: "beat-reaction-midpoint",
        name: "Reaction to the Midpoint",
        purpose: "A short beat where characters discuss how they missed the signs — blame, denial, reckoning.",
        timing: "~50%",
        stage: 4,
        stageId: "stage-4",
        vesperCue:
          "Current beat: 'Reaction to the Midpoint' — a breath before the second half. Characters reckon with what just happened. Help the writer find that moment of blame or denial.",
      },
      {
        id: "beat-plan-made",
        name: "A Plan is Made",
        purpose: "A hasty, flawed plan — not well thought out, possibly impossible to implement.",
        timing: "~55%",
        stage: 4,
        stageId: "stage-4",
        vesperCue:
          "Current beat: 'A Plan is Made' — a desperate, probably wrong plan. Help the writer sketch the plan and build in why it's going to fail.",
      },
      {
        id: "beat-bad-guys-close-in",
        name: "Bad Guys Close In",
        purpose: "The monster draws nearer — the MC may see it directly or its aftermath. Fear sinks in. Things get progressively worse.",
        timing: "~60%",
        stage: 4,
        stageId: "stage-4",
        vesperCue:
          "Current beat: 'Bad Guys Close In' — the monster is getting closer. Help the writer escalate the dread in a chain of progressively worse events.",
      },
      {
        id: "beat-sneak-attack",
        name: "The Sneak Attack",
        purpose: "The jump scare — something the characters and readers don't see coming. Makes survival feel uncertain.",
        timing: "~65%",
        stage: 4,
        stageId: "stage-4",
        vesperCue:
          "Current beat: 'The Sneak Attack' — the ambush, the thing no one sees coming. Help the writer design a genuine surprise that raises the mortal stakes.",
      },
      {
        id: "beat-raising-stakes",
        name: "Raising Stakes / The Second Doorway",
        purpose: "The MC realizes they must change but doesn't yet act. Internal monsters and deep-rooted flaws close in.",
        timing: "~70%",
        stage: 4,
        stageId: "stage-4",
        vesperCue:
          "Current beat: 'Raising Stakes / Second Doorway' — the MC knows they must change but can't yet. Help the writer surface the internal monster that mirrors the external one.",
      },
      {
        id: "beat-the-chase",
        name: "The Chase",
        purpose: "The monster pursues — characters lack the skills or tools to fight it yet. Characters may die.",
        timing: "~72%",
        stage: 4,
        stageId: "stage-4",
        vesperCue:
          "Current beat: 'The Chase' — the monster in pursuit, the heroes outmatched. Help the writer build the chase and what it costs them.",
      },
      {
        id: "beat-gather-team",
        name: "5-Step Finale: Step 1 — Gather the Team",
        purpose: "Gather allies, weapons, or tools needed for the confrontation (may be solo or limited by a dwindling cast).",
        timing: "~73%",
        stage: 4,
        stageId: "stage-4",
        vesperCue:
          "Current beat: 'Gather the Team' — assembling what's left for the final push. Help the writer figure out who or what the MC has going into the confrontation.",
      },
      {
        id: "beat-failed-confrontation",
        name: "Steps 2 & 3 — Storming the Castle / Failed Confrontation / All is Lost",
        purpose: "The MC attempts to destroy the monster but fails — they don't yet have what it takes.",
        timing: "~74%",
        stage: 4,
        stageId: "stage-4",
        vesperCue:
          "Current beat: 'Failed Confrontation / All is Lost' — the attempt that fails. The MC goes in without the one thing they truly need. Help the writer stage the collapse.",
      },
      {
        id: "beat-tp4",
        name: "Turning Point #4 — Black Moment / Dark Night of the Soul",
        purpose: "After the major setback, hope is lost. The link between the monster and the MC's internal conflict becomes clear. The novel's lowest point — an ACTION beat that pushes the MC to rock bottom.",
        timing: "75%",
        stage: 4,
        stageId: "stage-4",
        vesperCue:
          "Current beat: 'Black Moment / Dark Night of the Soul' — rock bottom. Hope is gone, the internal and external monsters align. Help the writer find the single worst moment for their MC.",
      },
    ],
  },
  {
    id: "stage-5",
    number: 5,
    name: "Final Push",
    coverage: "80–90%",
    ghostLabel: "Ghost 5 (The Truth)",
    beats: [
      {
        id: "beat-sage-advice",
        name: "Sage Advice Delivered",
        purpose: "The MC gains new information on how to defeat the monster — through someone they seek or through soul-searching.",
        timing: "~80%",
        stage: 5,
        stageId: "stage-5",
        vesperCue:
          "Current beat: 'Sage Advice Delivered' — the crucial insight arrives. Help the writer find where that wisdom comes from and what it unlocks.",
      },
      {
        id: "beat-aha-moment",
        name: "The 'Aha!' Moment / Break Into 3",
        purpose: "The MC realizes what they must do — not only to fix the external problems but to fix themselves.",
        timing: "~80%",
        stage: 5,
        stageId: "stage-5",
        vesperCue:
          "Current beat: 'The Aha Moment / Break Into 3' — the realization that changes everything. What must the MC do AND become? Help the writer find both answers at once.",
      },
      {
        id: "beat-seeking-beast",
        name: "The Finale: Seeking Out the Beast",
        purpose: "The MC proves they've learned the theme — they approach rather than flee. The plan is enacted.",
        timing: "80–90%",
        stage: 5,
        stageId: "stage-5",
        vesperCue:
          "Current beat: 'Seeking Out the Beast' — the MC turns and walks toward the monster. Help the writer stage the approach that proves the theme is lived, not just understood.",
      },
      {
        id: "beat-tp5",
        name: "Turning Point #5 — True Cost Revealed",
        purpose: "In confronting the monster, the MC discovers that overcoming it requires confronting their internal monsters too — they will be irrevocably changed.",
        timing: "~90%",
        stage: 5,
        stageId: "stage-5",
        vesperCue:
          "Current beat: 'True Cost Revealed' — the price of winning. Help the writer name what the MC must give up or become in order to defeat the monster.",
      },
      {
        id: "beat-final-battle",
        name: "Step 5: Final Battle — Sacrifices Are Made (or Not)",
        purpose: "The MC either defeats the internal conflict and wins, or fails and succumbs to their weaknesses.",
        timing: "~90–99%",
        stage: 5,
        stageId: "stage-5",
        vesperCue:
          "Current beat: 'Final Battle / Sacrifices Made' — the last confrontation. Help the writer decide: does the MC pay the cost and win, or refuse and fall?",
      },
    ],
  },
  {
    id: "stage-6",
    number: 6,
    name: "The Aftermath",
    coverage: "Final 5%",
    ghostLabel: "Ghost 5 (The Truth) — continued",
    beats: [
      {
        id: "beat-fallout",
        name: "The Fallout",
        purpose: "Show the consequences of the final choice. If the MC failed, the monster wins. If they succeeded, hint that the monster may return.",
        timing: "~99%",
        stage: 6,
        stageId: "stage-6",
        vesperCue:
          "Current beat: 'The Fallout' — the world after. Help the writer show the consequences of the final choice and leave the right door ajar.",
      },
      {
        id: "beat-final-image",
        name: "The Final Image",
        purpose: "A mirror to the opening image — who the MC becomes after their ordeal.",
        timing: "Last 1%",
        stage: 6,
        stageId: "stage-6",
        vesperCue:
          "Current beat: 'The Final Image' — the mirror of the first. Help the writer close the loop: who has this person become? Show, don't tell.",
      },
    ],
  },
];

/** Flat ordered array of all beats — convenient for index-based navigation */
export const ALL_BEATS = STAGES.flatMap((s) => s.beats);

/** Total number of beats */
export const TOTAL_BEATS = ALL_BEATS.length;

/** Map beat id → flat index */
export const BEAT_INDEX = Object.fromEntries(
  ALL_BEATS.map((b, i) => [b.id, i])
);
