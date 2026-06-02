# Lovable Spec — "The Library" (Monster Method app front page)

**Goal:** Re-theme the Monster Method app's landing/front page so it feels like stepping into the **library of Vesper Manor** — atmospheric continuity with the Parlor, so the whole product reads as rooms of one haunted Victorian manor. **Re-skin the front page only; preserve all existing Monster Method functionality and routes.** Vesper is NOT present here — the Library is the quiet, candlelit archive where the writer's stories live.

---

## Visual direction
- **Setting:** a towering Victorian manor library at night — floor-to-ceiling dark walnut/mahogany shelves, a rolling brass ladder, leather-bound tomes, tall arched windows with moonlight and faint fog, an oil-lamp writing desk.
- **Mood:** hushed, candlelit, a little eerie but inviting. Gothic-cozy, NOT haunted-house jump-scare. "A library that's been waiting for you."
- **Palette:** deep charcoal / near-black grounds; warm candle ambers & golds for glow/accents; oxblood, burgundy, forest-green leather tones; brass/gold metallics; parchment/cream for text surfaces. Avoid pure white — use warm off-white.
- **Lighting:** warm pools of candlelight, soft vignette, gentle bloom on light sources. Subtle, not theatrical.
- **Typography:** refined serif display for headings (Cormorant, EB Garamond, or Playfair Display — Victorian-gothic but legible); clean readable serif/humanist sans for body; generous line spacing.
- **Texture:** subtle parchment grain and faint wood grain on panels. Tasteful, not busy.

## UX / content mapping
- **Hero:** a title plate — e.g. "The Library · Vesper Manor" — with one short evocative line.
- **Stories as books:** reframe existing entry points — each story/project is a leather book on a shelf; "New story" = a blank embossed spine / "blank grimoire."
- **Primary CTA:** begin/continue plotting (the Monster Method flow), styled like opening a book.
- **Reciprocal door:** a subtle "doorway" element that links back to the Parlor (where Vesper is). The Parlor will link here too.
- Keep the actual Monster Method plotting tool intact — this is a skin of the front page, not a rebuild.

## Accessibility (core audience = neurodivergent writers — important)
- Body text meets WCAG AA contrast (warm off-white on dark). Atmosphere via imagery/borders, never by lowering text contrast.
- Avoid heavy animation/flicker/autoplay motion; any candle flicker or fog drift is subtle and respects `prefers-reduced-motion`.
- Calm, uncluttered layout; one clear focal CTA; predictable navigation. Legibility beats theme.

## Motion (optional, subtle)
- Faint candle flicker, slow fog drift, gentle glow-on-hover for books — all gated by `prefers-reduced-motion`.

## Responsive
- Works on mobile: shelves stack, ladder/desk are decorative and can hide.

## Copy tone
- Sparse, evocative, in the manor's voice but NOT Vesper speaking (she's in the Parlor). Section labels like "Your Shelves," "Begin a New Tome," "The Stacks." Don't overwrite.

## Do NOT include
- No references to the secret/lore reveal arc. No "hackathon"/meta. No Vesper dialogue. No story content.

---

**One-line ask for Lovable:** "Re-theme the front/landing page as a candlelit Victorian manor library per this spec — atmospheric, WCAG-AA readable, reduced-motion friendly — while preserving all existing Monster Method functionality and routes."
