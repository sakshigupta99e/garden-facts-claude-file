# The Estate Garden

A 3D walk through a formal estate garden, built with three.js. You start inside a mansion's entrance hall. The front doors swing open and you step out onto a stone terrace, with the whole garden spread out below.

## What's in it

- **The mansion:** a wide stone façade with three storeys of tall windows, a columned portico with a pediment, double front doors and a balustraded terrace with steps down to the garden. Windows light up after dark.
- **Formal beds:** eight hedged beds in mirrored pairs on either side of the central gravel walk: squares, circles, diamonds and long rectangles, plus clipped box strips and topiary. Each bed holds one category and has a bronze name plaque.
  - **Poisonous Plants:** foxglove, lily of the valley, monkshood, deadly nightshade, castor bean, oleander
  - **Night Flowers:** queen of the night, moonflower, night-blooming jasmine, evening primrose, four o'clock flower, night phlox. These open (and softly glow) after dark.
  - **Carnivorous Plants** (in raised bog beds): Venus flytrap, yellow pitcher plant, Cape sundew, giant Malaysian pitcher plant, cobra lily, butterwort
  - **Rare Flowers:** titan arum, Rafflesia, jade vine on a pergola, Middlemist's red camellia, chocolate cosmos, ghost orchid
- **The pond:** a large oval pool with a carved stone edge and steps down to the water, a tiered fountain, a reflecting canal crossed by an arched stone bridge, and stone benches.
  - The water uses real-time reflection and refraction with animated ripples and sun glints.
  - The floor deepens from pale pebbles at the edge to blue-green at the centre.
  - Mallards swim with V-shaped wakes, dip their heads or rest on the edge. Koi swim below the surface.
  - Water lilies and lotus, reeds, cattails and irises grow around it.
- **Light and sky:** a physically based sky (three.js `Sky`) moves through morning, noon, sunset and a starry, moonlit night. Shadows, lamp posts, lamp reflections in the water, a soft breeze that sways every plant, and ambient sound (wind, the fountain, birds, ducks and crickets at night).

Every plant is generated procedurally: leaves, petals, veins and textures are built in code, with no image files.

## Controls

- **Look:** drag (mouse or touch)
- **Walk:** W A S D or arrow keys (Shift to walk faster); on touch screens, use the pad in the corner
- **Learn about a plant:** stop and look at it, then press **E** or tap the name that appears. You can also click or tap any plant directly. The camera eases in on it and a card shows its name, type, origin and fun facts.
- **Time of day:** Morning, Noon, Sunset, Night or Auto (a full day every four minutes)

## Run it

Open `index.html` in a modern browser with WebGL. There's no build step. It needs an internet connection to fetch three.js from jsDelivr.

## Earlier version

`breeze-garden.html` is the previous 2D garden ("Breeze Garden") with its three.js sky and landscape layer.
