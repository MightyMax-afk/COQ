#!/bin/sh
# From the repository root, using the COQ sources at be72c2b0.
set -eu
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -R src "$tmp/engine"
{
 echo 'import {G} from "./state.js";import {FINAL_DEPTH,ACT1_END} from "./config.js";export function endGame(){}'
 sed -n '407,425p;438,439p' src/game.js
 sed -n '136,204p' src/render.js
} > "$tmp/engine/game.js"
echo 'export const MUSIC={}' > "$tmp/engine/audio.js"
cat > "$tmp/main.js" <<'JS'
export {G} from './engine/state.js'
export {genLevel,saveLevel,los} from './engine/worlds.js'
export {biomeFor,entSpriteId} from './engine/game.js'
export {PAL,SPRITE_LINES} from './engine/atlas.js'
JS
npx --yes esbuild@0.28.2 "$tmp/main.js" --bundle --format=iife --global-name=COQ --minify --outfile=demo-3d/world.js
