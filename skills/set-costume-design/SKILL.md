---
name: set-costume-design
description: Design sets and costumes that tell the story and survive AI generation — visual world rules, palette ownership, silhouette-first costume, hero props, dressing density, continuity of place and outfit. Use when designing a location, outfit, or prop.
version: 0.1.0
---

# Set and costume design

Use this skill whenever a place, an outfit, or a prop has to carry
meaning — which is every scene. It works for any film, genre,
medium, platform, or model: generated footage, code-rendered
frames, animation, or live-action look. The character inside the
clothes is [hollywood-character](../hollywood-character/SKILL.md),
keeping place and outfit identical across clips is
[continuity-supervisor](../continuity-supervisor/SKILL.md), the
light that reveals the set is
[lighting-design](../lighting-design/SKILL.md), the overall locked
look is [style-presets](../style-presets/SKILL.md), the grade that
must not fight the palette is [color-grade](../color-grade/SKILL.md),
and wording the design into a prompt is
[prompt-translator](../prompt-translator/SKILL.md); this skill is
what the world and the wardrobe *are*.

One rule governs everything below: **the audience reads set and
costume before a word is spoken, and the generator redraws both
from your description every clip — so design in locks, not in
adjectives.** "A cosy kitchen" is a new kitchen every generation.
"A narrow galley kitchen, sage-green cabinets, one round window
over the sink, copper pans on the left wall" is the same kitchen
every time. Every decision below ends as a short lock you can paste
verbatim into every prompt that shows it (see
[credit-saver](../credit-saver/SKILL.md) for why verbatim beats
paraphrase).

## 1. Write the world rules before designing anything

Three to five rules that every set and outfit in the film obeys,
written once, on paper:

- **Era and place in one line** — not "old-fashioned" but "coastal
  fishing town, present day, everything salt-worn." Era decides
  materials, technology, signage, and what must never appear.
- **The material palette** — the five or six materials the world is
  made of (weathered wood, galvanised steel, wet stone, wool,
  brass). A material outside the list needs a story reason; random
  materials are how generated worlds feel like stock footage.
- **The colour palette with owners** — three to five colours, each
  owned by something: the world, the hero, the antagonist, the
  past. Ownership is what makes a frame readable at thumbnail size
  (see [thumbnail-design](../thumbnail-design/SKILL.md)): if the
  hero owns red, nothing else in frame is red, and the eye finds
  them in any shot.
- **The wear level** — pristine, lived-in, or decaying, per place.
  Wear is storytelling: the same room at three wear levels is three
  points in a life. Generated sets default to showroom-clean; ask
  for the wear explicitly or it will not be there.
- **What the world forbids** — the anachronisms and intrusions that
  break it (no plastic, no screens, no modern cars). This list goes
  into the negative prompt verbatim.

## 2. Design the set as a lock, not a mood

For each recurring location, fill one design sheet
([design-sheet-template.md](design-sheet-template.md)) and lock:

- **Layout in one sentence** — shape and the fixed landmarks with
  their sides: "long room, door at the far end, fireplace on the
  left wall, tall windows on the right." Landmarks with sides are
  what continuity is checked against; a room without them
  rearranges itself between clips.
- **The hero surface** — the one background the camera returns to
  (the wall behind the desk, the harbour behind the boat). Design
  it first and best; it is in half your shots.
- **Dressing in three layers** — architecture (fixed), furniture
  (moves between scenes, not within), and small dressing (the
  objects that say who lives here). Small dressing is where
  character lives: three chosen objects beat thirty random ones,
  and each chosen object is a lock candidate.
- **Density by shot size** — wide shots need silhouette and big
  shapes; close shots need texture. A set dressed only for wides
  looks empty in close-up, and one dressed only for close-ups
  looks cluttered in wides. Note which layer carries which shot
  size (see [shot-design](../shot-design/SKILL.md)).
- **Practical light sources in frame** — windows, lamps, screens,
  fireplaces are set dressing that also lights; place them with
  [lighting-design](../lighting-design/SKILL.md), not after it.
- **The exit and entrance geography** — where people enter, exit,
  and cross. If the door moves, the blocking breaks.

One-off locations get a short lock (layout + palette + wear + one
landmark); recurring locations get the full sheet. Never spend
recurring-location effort on a place seen once — that is credits
(see [credit-saver](../credit-saver/SKILL.md)).

## 3. Costume: silhouette first, detail last

- **Silhouette is the identity.** At phone size, in a wide shot,
  in motion, the audience recognises shape before face: the long
  coat, the wide hat, the fitted suit, the bulky parka. Choose each
  main character a silhouette no one else in the film shares, and
  lock it in words a generator can hold: garment, length, fit,
  one signature item.
- **One signature item per character** — the scarf, the boots, the
  brass key on a cord. It survives angle changes, reads in
  thumbnails, and gives continuity a single thing to check. More
  than one signature item and none of them is.
- **Colour ownership applies to people too** (section 1). Two
  characters in the same palette merge into one blob in wide
  shots; separate them by value (light vs dark) if not by hue.
- **Fabric behaviour, not just fabric name** — how it moves and
  catches light: "heavy wool coat, stiff collar, matte" generates
  differently from "silk shirt, soft sheen, moves with air."
  Movement is where generated cloth fails (melting hems, phantom
  sleeves); stiff, structured garments survive motion better than
  flowing ones, so put flowing fabric in slow shots.
- **Fit and wear tell the story** — tailored vs borrowed, new vs
  mended, clean vs travel-dirty. Costume state is a continuity
  item: if the coat is torn in scene 4 it is torn in scene 5
  (log it with [continuity-supervisor](../continuity-supervisor/SKILL.md)).
- **The outfit lock** — one verbatim block per character per
  outfit: garments top to bottom, colours, signature item, hair
  and footwear included. Paste it unchanged into every prompt
  showing that outfit; paraphrasing a lock is how a blue coat
  becomes a navy jacket becomes a black hoodie.
- **Changes of outfit are story beats.** A character who changes
  clothes has changed state — disguise, promotion, mourning,
  morning. Plan outfit changes on the design sheet against the
  script, never improvise them per clip.

## 4. Hero props

- A prop the story touches (the letter, the key, the instrument)
  gets the same treatment as a character: one lock describing
  material, colour, size relative to a hand, and one distinguishing
  mark. "A brass key" is a new key every clip; "an oversized brass
  key, green patina in the teeth, red thread tied through the bow"
  is the same key.
- **Scale anchors** — state size against something always in frame
  (a hand, a doorway, a table edge). Generators drift prop scale
  more than any other attribute.
- **Hands are the risk.** A prop being picked up, handed over, or
  operated is the highest-corruption action in generation. Prefer
  the prop already held, already placed, or shown in insert shots;
  spend the interaction only where the story needs it (see
  [credit-saver](../credit-saver/SKILL.md) and
  [salvage-editor](../salvage-editor/SKILL.md)).
- **Text on props is forbidden by default** — labels, signs,
  screens, and book covers generate as gibberish. Design props
  text-free, or add the text in the edit
  ([code-video](../code-video/SKILL.md),
  [streaming-editor](../streaming-editor/SKILL.md)).

## 5. Dressing for the generator, not just the eye

- **Fewer, bigger, named things.** Ten named objects hold; fifty
  unnamed ones become noise. If an object matters, name it in the
  lock; if it does not, keep the surface clean rather than
  cluttered.
- **Avoid the corruption magnets** unless the story needs them:
  mirrors and reflective glass (invented reflections), crowds of
  small identical items (bookshelves, market stalls, fences —
  they shimmer and multiply), intricate patterns (checks, stripes,
  lace — they crawl in motion), and transparent materials. When
  needed, keep them static, distant, or out of focus.
- **Backgrounds must survive the cut.** The wall behind a character
  in shot A is behind them in shot B from another angle; design
  the full room, not the one photographed corner, or reverse
  angles invent a different room.
- **Vertical is a different set.** In 9:16 the sides are cropped
  away; landmarks and dressing must live in the centre column or
  they do not exist (see
  [vertical-framing](../vertical-framing/SKILL.md)). Check the
  design sheet against both aspect ratios if both are delivered.
- **Still-first for hero sets and outfits.** Generate or build the
  locked still of the set and of each outfit first, approve it,
  then animate from it — the still is the reference every clip is
  judged against, and approving a still is cheaper than rejecting
  clips.

## 6. Continuity of place and outfit

- One design sheet per recurring location and per character outfit;
  the sheet is the source of truth, the prompt lock is copied from
  it, never rewritten from memory.
- Log state changes on the sheet as they happen: damage, dirt,
  moved furniture, outfit changes, props gained or lost — with the
  scene they changed in. The next clip's lock is the sheet's
  current state, not the original design.
- Series work: the sheets belong in the series bible, versioned
  with it (see [series-bible](../series-bible/SKILL.md)); a
  redesigned set or outfit is a bible version bump, not a quiet
  drift.

## 7. Failure table

| Failure | Cause | Fix |
|---|---|---|
| Same room, different layout each clip | Mood description, no landmark lock | Layout sentence with landmarks and sides, pasted verbatim |
| Hero lost in the frame | Palette shared with the set | Colour/value ownership; signature item |
| Coat changes colour/style between clips | Lock paraphrased per prompt | One outfit lock, copied unchanged |
| Set looks like a showroom | Wear never specified | Wear level on the sheet, in the lock |
| Bookshelf/market shimmers | Crowds of small identical items | Fewer, bigger, named objects; keep distant/static |
| Prop grows or shrinks | No scale anchor | Size stated against hand/door/table |
| Gibberish text on signs and labels | Text designed into props/set | Text-free design; add text in the edit |
| Reverse angle shows a different room | Only one corner designed | Design the full room; hero surface plus opposite wall |
| Flowing fabric melts in motion | Fabric behaviour ignored | Structured garments for motion; flowing for slow shots |
| Vertical crop loses the set | Dressing at the frame edges | Centre-column landmarks for 9:16 |

## 8. Pass/fail QC

Check before generating, and again on the first frames of every
clip (frame-check with [vision-editor](../vision-editor/SKILL.md)):

- [ ] World rules written: era/place, materials, palette with
  owners, wear level, forbidden list.
- [ ] Every recurring location has a design sheet with a layout
  sentence (landmarks + sides) and a verbatim set lock.
- [ ] Every main character has a unique silhouette, one signature
  item, and a verbatim outfit lock per outfit.
- [ ] Hero props locked with material, distinguishing mark, and a
  scale anchor; no designed-in text.
- [ ] Corruption magnets (mirrors, small-item crowds, intricate
  patterns, transparency) absent, static, distant, or justified.
- [ ] Design checked in every delivered aspect ratio.
- [ ] State changes (damage, dirt, moves, outfit changes) logged
  on the sheet with their scene.
- [ ] First frames match the locks: layout, palette owners,
  silhouette, signature item, prop scale.

Any unchecked box is a fix on paper, not a generation to gamble on.
