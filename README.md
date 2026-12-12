# Breeze Garden

An interactive garden you can walk through in the browser. Nine themed beds (tea garden, healing bed, poison corner, carnivorous bog, night garden, rare blooms, wildflower meadow, edible flowers and water's edge) hold 124 hand-drawn plant species. Tap a flower to open its fact card.

## Layout

The garden is a round formal parterre, so it reads as one pattern from the bird's-eye view and stays connected as you walk:

- A round pond in the middle, with a stone kerb and a ring of marginal plants inside a low box hedge.
- A gravel walk around the pond, and a second one around the outside of the beds.
- Eight matching ring-segment beds edged with clipped box hedges, separated by straight gravel paths. Each bed has a plaque facing the pond walk.
- The stream runs into the pond along a straight, stone-edged channel, crossed by two little bridges.
- Topiary balls on the outer bed corners and yew cones on the lawn by the garden wall.

## Fact cards

Each card shows the plant's common and scientific names, where it's native to, its category tags and three short checked facts. On a desktop it appears as a bubble pointing at the flower. On a phone it slides up from the bottom, and the camera frames the flower above it. On short landscape screens it opens as a side panel.

## Graphics

The flowers, beds, pond and lawn are hand-drawn on a 2D canvas. A three.js layer (loaded from jsDelivr) adds what's around them:

- **Behind the garden:** a shader sky with drifting clouds, a sun glow, and stars, a cratered moon and a hint of the Milky Way at night; rolling hills, a stream valley with a rocky spring and hazy snow-capped mountains; about 1,500 trees that sway in the wind; a flock of birds.
- **In front:** pollen that glows when the sun is behind it, fireflies in the night garden, and soft sun rays with a lens flare.

The 3D camera follows the 2D one exactly. If WebGL or the CDN isn't available, the page draws its original 2D sky and mist instead.

## Run it

Open `index.html` in any modern browser. There's no build step and nothing to install. The 3D layer needs an internet connection the first time, to fetch three.js.

## Controls

- Drag to walk; hold ⟲ ⟳ (or use two fingers) to turn
- Tap a bud or flower for its fact card
- Dock buttons: Bird's-eye map, Fun facts on/off, Sound, Shake (scatters petals)
