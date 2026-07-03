# Drop-in: ranged-class sprites (Scout / Arcanist / Pyromancer / Spellblade)

New file: copy `src/art/ranged-classes.js` into your repo at the same path.
Then apply the three small patches below.

---

## 1) `src/atlas.js`

**Add the import** next to the other art imports:

```js
import * as Ranged from './art/ranged-classes.js';
```

**In `SPRITE_LINES`**, after the `player_knight_v2 / player_rogue_v2` line, add:

```js
  // ranged classes — Act I look + Act II ornate upgrade
  player_scout:Ranged.HERO64_SCOUT_V1,           player_scout_v2:Ranged.HERO64_SCOUT_V2,
  player_arcanist:Ranged.HERO64_ARCANIST_V1,     player_arcanist_v2:Ranged.HERO64_ARCANIST_V2,
  player_pyromancer:Ranged.HERO64_PYROMANCER_V1, player_pyromancer_v2:Ranged.HERO64_PYROMANCER_V2,
  player_spellblade:Ranged.HERO64_SPELLBLADE_V1, player_spellblade_v2:Ranged.HERO64_SPELLBLADE_V2,
```

**Replace** the arrow entry

```js
  arrow:ART.SP_ARROW,
```

with:

```js
  arrow:Ranged.SP_ARROW2,          // refreshed Scout arrow
  missile:Ranged.SP_MISSILE,       // Arcanist / Spellblade bolt
  firebolt:Ranged.SP_FIREBOLT,     // Pyromancer bolt
  fire_tile:Ranged.TILE_FIRE_FRAMES, // burning ground, 2-frame flicker
```

**In `SPRITE_ANIM`**, add to the first line (heroes) and the fx line:

```js
  player_scout:1, player_scout_v2:1, player_arcanist:1, player_arcanist_v2:1,
  player_pyromancer:1, player_pyromancer_v2:1, player_spellblade:1, player_spellblade_v2:1,
  fire_tile:1,
```

**In `CATEGORIES`**, extend the `fx` matcher so the new sprites land in the
Status FX sheet rows:

```js
  { key:'fx', label:'Status FX', match:id => ['poison','burn','bleed','regen','weaken','missile','firebolt','fire_tile'].includes(id) },
```

(`arrow` already sits in `items`.)

---

## 2) `src/render.js`

**Player sprite pick** (~line 286) — extend the class chain:

```js
  let playerSpr = inAct2 ? "player_v2" : "player";
  if(G.player && G.player.classId==="knight") playerSpr = inAct2 ? "player_knight_v2" : "player_knight";
  else if(G.player && G.player.classId==="rogue") playerSpr = inAct2 ? "player_rogue_v2" : "player_rogue";
  else if(G.player && ["scout","arcanist","pyromancer","spellblade"].includes(G.player.classId))
    playerSpr = inAct2 ? `player_${G.player.classId}_v2` : `player_${G.player.classId}`;
```

**Fire tiles** (~line 280) — use the real burning-tile art instead of the
status icon:

```js
  if(G.fireTiles){ for(const f of G.fireTiles){ if(G.visible[f.y]&&G.visible[f.y][f.x]) glyph(f.x,f.y,"▲","#ff6a00",true,"fire_tile"); } }
```

---

## 3) `src/game.js`

**`traceShot`** (~line 755) — carry a sprite id on each shot tile:

```js
function traceShot(x1,y1,x2,y2,col,sprite){
  let dx=Math.abs(x2-x1),dy=Math.abs(y2-y1),sx=x1<x2?1:-1,sy=y1<y2?1:-1,err=dx-dy,x=x1,y=y1;
  while(!(x===x2&&y===y2)){
    const e2=2*err; if(e2>-dy){err-=dy;x+=sx;} if(e2<dx){err+=dx;y+=sy;}
    if(!(x===x2&&y===y2)) G.shots.push({x,y,col,sprite});
  }
}
```

**`playerRangedFire`** (~line 487) — pick the projectile per class:

```js
function playerRangedFire(target,count){
  const col=G.player.pyroClass?"#ff6a00":"#6fe4ff";
  const spr=G.player.pyroClass?"firebolt":(G.player.classId==="scout"?"arrow":"missile");
  for(let i=0;i<count;i++){
    if(!target.alive) break;
    traceShot(G.player.x,G.player.y,target.x,target.y,col,spr);
    attack(G.player,target,true);
  }
  // Pyromancer: the impact leaves a burning tile on the target square
  if(G.player.pyroClass&&target.alive!==false&&target.hp>0) placeFire(target.x,target.y);
}
```

(The shot renderer already does `s.sprite||"arrow"`, so monster shots keep
their current look.)

---

## Notes

- All grids use only codes already present in `PAL` (`src/palette.js`) — no
  palette changes needed.
- Hero sprites are 64×64, projectiles 32×32, fire tile 64×64 ×2 frames — all
  sizes the renderer already scales.
- The baked PNG spritesheet (`assets/spritesheet.png`) is optional override
  art; the new ids simply won't be overridden until you re-bake it
  (`export-spritesheet.html` / `tools/make-spritesheet.mjs`) — the procedural
  art above renders regardless.
- Chosen variations: Scout = Feathered Cap → Hooded Ranger · Arcanist =
  Circlet Scholar → Hooded Mystic · Pyromancer = Flame Palm → Ember Crown ·
  Spellblade = Half-and-Half → Runeblade.
