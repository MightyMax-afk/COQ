# Handoff: Ranged-Class Sprites for Caves of Qlaude

## Overview
Adds the missing pixel art for the four ranged character classes in
**MightyMax-afk/COQ** (branch `main`) — Scout, Arcanist, Pyromancer,
Spellblade — plus their projectiles and the Pyromancer's burning ground
tile. Today these classes fall back to the Wanderer hero sprite, all
projectiles reuse the generic `arrow` sprite, and burning tiles reuse the
tiny `burn` status icon.

## Your task
1. Clone `MightyMax-afk/COQ`, create a branch (e.g. `feat/ranged-class-sprites`).
2. Copy `src/art/ranged-classes.js` from this bundle into the repo at the
   **same path** (`src/art/ranged-classes.js`). Use it **verbatim** — it is
   production-format code, not a design reference. It matches the repo's
   existing sprite convention exactly (`S()` string grids from
   `src/palette.js`, same PAL codes, same style as `src/art/heroes64.js`).
3. Apply the three small patches in `PATCHES.md` (atlas.js, render.js,
   game.js). The patches show exact before/after code with approximate line
   numbers; if the code has drifted, match by content.
4. Test locally: `python3 -m http.server 8000` in the repo root, open
   http://localhost:8000/, start a run as each ranged class (class picker on
   the start screen), and confirm:
   - Each class shows its own hero sprite on the map (not the Wanderer).
   - Reaching Act II (or setting `G.player.everAct2 = true` in the console)
     swaps to the ornate `_v2` sprite.
   - Scout shots draw the arrow; Arcanist/Spellblade shots draw the cyan
     missile; Pyromancer shots draw the fire bolt.
   - Pyromancer impacts leave animated burning tiles (2-frame flicker).
   - No console errors; a sprite typo logs a "sprite not square" warning
     from `S()` — there should be none.
5. Optionally run the sheet re-bake check: open
   http://localhost:8000/export-spritesheet.html and confirm the new ids
   appear in the Heroes / Status FX / Items rows. Re-baking
   `assets/spritesheet.png` is NOT required — the procedural art renders
   without it (the PNG sheet is an optional override layer, see
   `docs/SPRITES.md`).
6. Commit and open a PR titled **"Add ranged-class hero sprites, projectiles,
   and burning-tile art"**. Summarize: new art module + 3 wiring patches, no
   balance/mechanics changes.

## About the bundled files
- `src/art/ranged-classes.js` — **ship verbatim.** 13 sprites as `S()`
  grids: 8 heroes (64×64), 3 projectiles (32×32), 1 burning tile
  (64×64 × 2 frames). Uses only PAL codes already defined in
  `src/palette.js`; no palette changes needed. All grids validated square.
- `PATCHES.md` — the exact wiring edits (reproduced below in short form).
- `reference/*.png` — renders of each sprite at native resolution, so you
  can verify in-game output pixel-for-pixel. These are reference images
  only; do not add them to the repo.

## Wiring summary (full code in PATCHES.md)
- **`src/atlas.js`**: import the new module; register
  `player_scout(_v2)`, `player_arcanist(_v2)`, `player_pyromancer(_v2)`,
  `player_spellblade(_v2)`, `missile`, `firebolt`, `fire_tile` in
  `SPRITE_LINES`; point `arrow` at the refreshed art; add the new ids to
  `SPRITE_ANIM`; extend the `fx` category matcher.
- **`src/render.js`**: extend the player-sprite class chain (knight/rogue →
  also the four ranged classes, with the same `everAct2` v2 swap); draw
  fire tiles with `"fire_tile"` instead of `"burn"`.
- **`src/game.js`**: `traceShot()` gains a `sprite` parameter carried onto
  `G.shots`; `playerRangedFire()` picks `firebolt` / `arrow` / `missile`
  per class. Monster shots are untouched (`s.sprite||"arrow"` fallback).

## Chosen designs (approved by the game's author)
- **Scout** — Act I: Feathered Cap (nocked bow) → Act II: Hooded Ranger (ornate)
- **Arcanist** — Act I: Circlet Scholar (spellbook) → Act II: Hooded Mystic (orb)
- **Pyromancer** — Act I: Flame Palm → Act II: Ember Crown (flame hair, lava veins)
- **Spellblade** — Act I: Half-and-Half (steel + robe) → Act II: Runeblade (3 charge orbs)

## Fidelity
High-fidelity and final. The JS art module is the deliverable itself —
recreate nothing; wire it in as-is.

## Constraints
- Do not modify `src/palette.js`, monster/boss art, or any game mechanics.
- Keep the repo's no-build, ES-module structure — no tooling changes.
- Hero ids follow the existing `player_<class>` / `player_<class>_v2`
  naming so save-compat and the sheet layout logic just work.
