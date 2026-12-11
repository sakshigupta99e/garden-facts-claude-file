# Breeze Garden

An interactive garden you can walk through in the browser. Nine themed beds (tea garden, healing bed, poison corner, carnivorous bog, night garden, rare blooms, wildflower meadow, edible flowers and water's edge) hold over 100 hand-drawn plants. Tap a flower to read a fun fact about it.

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
