# Breeze Garden

An interactive garden you can walk through in the browser. It is a round formal parterre: eight themed beds (tea garden, healing bed, poison corner, carnivorous bog, night garden, rare blooms, wildflower meadow, edible flowers) set around a pond (water's edge), with low clipped box hedges, wide gravel walks and a stream. The beds hold 124 hand-drawn plants. Tap a flower to read where it comes from and three fun facts about it.

Mallard drakes, White Pekin ducks and a Pekin mother with her yellow ducklings paddle on the pond and stream. They are drawn from the 3D models in `models/`.

## Run it

Open `index.html` in any modern browser, keeping `ducks.webp` beside it. There's no build step and nothing to install. The 3D sky, hills and forest load three.js from a CDN; without it the hand-drawn garden still works.

## Controls

- Drag to walk; hold ⟲ ⟳ (or use two fingers) to turn
- Tap a bud or flower for its fact card
- Tap a duck to make it flap, splash and (with sound on) quack
- Dock buttons: Bird's-eye map, Fun facts on/off, Sound, Shake (scatters petals)

## Rebuilding the duck image

`ducks.webp` holds the two duck models pre-rendered from 13 headings and up to 4 viewing heights, with wings at rest, half raised and fully raised. To rebuild it after changing a model (needs Python 3 with numpy and Pillow, and a C compiler):

```sh
cd tools/duck-sprites
gcc -O2 -o rast rast.c -lm
python3 build.py
```

This writes `ducks.webp` at the top of the repo and `tools/duck-sprites/meta.json`. If the sprite sizes changed, paste `meta.json` into `DSPR.meta` in `index.html`.
