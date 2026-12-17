# Shorts styles — 20 viral presets

Twenty launch presets for vertical short-form (9:16, roughly
15–60 seconds). Pick one style, then pick a medium from
[medium-options.md](medium-options.md) — style is the look and
rhythm, medium is how it is made. Every preset is universal: any
topic, any genre, any model or tool. Copy the preset's prompt
block into your generation or code-video brief, then lock it —
the same block, verbatim, in every clip (see
[../continuity-supervisor/](../continuity-supervisor/)).

Short-form rules that apply to every preset below: the first
frame must read muted at phone size, captions are big and bold
and added in the edit (never generated inside the frame), the
caption band is reserved before generating (see
[../vertical-framing/](../vertical-framing/)), cuts land on
change not on a timer, and the ending loops or pays off the
opening promise (see [../hook-writing/](../hook-writing/) and
[../pacing/](../pacing/)).

Add your own preset with
[style-card-template.md](style-card-template.md) — keep the same
fields so `tools/check_styles.py` can validate it.

## The 20 Shorts presets

### S01 — Stickman Explainer

- **ID:** `stickman-explainer`
- **Best for:** One idea explained in under a minute: science, money, history, how things work
- **Look:** Single black stick figure on a plain ground, one prop at a time, lots of empty space
- **Palette and type:** Off-white or pale paper background, black line, one accent colour for the key object; bold rounded captions
- **Motion and cuts:** Cut on every new idea, figure redraws in a new pose instead of walking; zoom only as a cut
- **Captions and audio:** Big bold word captions timed to the voice; one soft pop or scratch sound per new drawing
- **Structure:** Question in frame one, wrong guess, the real mechanism in three steps, one-line payoff that loops to the question
- **Mediums:** `stickman`, `whiteboard`, `2d-animation`
- **Avoid:** Detailed backgrounds, many characters, tiny props, realistic faces — the emptiness is the style
- **Prompt block:** "minimal stickman drawing, single black stick figure, plain off-white background, one simple prop, bold clean lines, lots of empty space, no text in frame"

### S02 — Stickman Comedy Skit

- **ID:** `stickman-comedy`
- **Best for:** Jokes, relatable situations, tiny stories with a twist
- **Look:** Stick figures acting out a scene on a bare stage; emotion carried by pose and timing, not faces
- **Palette and type:** Plain light background, black figures, one coloured prop as the joke object; huge punchline word in captions
- **Motion and cuts:** Locked wide stage, cuts for reaction beats, hold one beat too long before the punchline
- **Captions and audio:** Voice or captions carry dialogue; silence before the punchline, one sting after it
- **Structure:** Setup in 3 seconds, escalation in two beats, punchline, freeze or loop back to the setup frame
- **Mediums:** `stickman`, `2d-animation`, `paper-collage`
- **Avoid:** Crowd scenes, lip-sync close-ups, prop handling with fingers, busy sets
- **Prompt block:** "minimal stickman comedy scene, black stick figures on a plain stage, one coloured prop, expressive poses, clean bold lines, empty background, no text in frame"

### S03 — Countdown Listicle

- **ID:** `countdown-listicle`
- **Best for:** Top-5 lists, rankings, 'things you didn't know'
- **Look:** One item fills the frame at a time with a giant number; consistent frame furniture every item
- **Palette and type:** Dark or saturated background, white/yellow giant numerals, same caption position throughout
- **Motion and cuts:** Hard cut per item, fastest item last; number slams in, item image pushes in slightly
- **Captions and audio:** Number spoken or captioned first, one fact per item, rising music tension toward number one
- **Structure:** Promise the list and tease number one, items 5 to 2 fast, number one held longest with the payoff fact
- **Mediums:** `photo-archive`, `data-viz-code`, `3d-animation`, `live-action-look`
- **Avoid:** Items that need paragraphs, uneven item lengths, revealing number one in the thumbnail text
- **Prompt block:** "bold countdown listicle frame, one subject centred, giant number graphic added in edit, saturated clean background, high contrast, no text in the generated image"

### S04 — Myth vs Fact

- **ID:** `myth-vs-fact`
- **Best for:** Debunking, misconceptions, 'you've been doing it wrong'
- **Look:** Split feeling: wrong way shown plainly, then the same scene done right with a visible difference
- **Palette and type:** Muted grey-red for the myth half, clean bright colour for the fact half; MYTH/FACT labels added in edit
- **Motion and cuts:** Same framing for both halves so the difference reads instantly; snap cut between them
- **Captions and audio:** Confident wrong claim first, pause, correction with emphasis on the changed word
- **Structure:** State the myth as fact, show it failing, reveal the fact in the identical shot, one-line rule to remember
- **Mediums:** `live-action-look`, `2d-animation`, `stickman`, `screen-ui`
- **Avoid:** Mocking the viewer, claims you cannot source, differences too small to see at phone size
- **Prompt block:** "same scene shown two ways, first muted and wrong, then bright and correct, identical framing, clear visible difference, clean background, no text in frame"

### S05 — Before / After Transformation

- **ID:** `before-after`
- **Best for:** Makeovers, repairs, cleaning, skill progress, renovations
- **Look:** Identical angle before and after; the transformation is the only thing that changes
- **Palette and type:** Before: flat, dull, slightly desaturated. After: warm, saturated, brighter key light
- **Motion and cuts:** Hold the before one beat longer than comfortable, whip or match cut to after, slow push on the result
- **Captions and audio:** Music drop or silence on the reveal; captions name the time or effort it took
- **Structure:** Worst frame first, one glimpse of the work, reveal held, final frame matches the first for the loop
- **Mediums:** `real-footage`, `live-action-look`, `miniature-diorama`, `3d-animation`
- **Avoid:** Different angles before/after, filters doing the work instead of the change, hiding the effort
- **Prompt block:** "identical camera angle before and after transformation, same framing and background, dull flat light first then warm bright light, clear visible change, no text in frame"

### S06 — POV Scenario

- **ID:** `pov-scenario`
- **Best for:** 'POV: you are…' situations, relatable moments, roleplay hooks
- **Look:** First-person framing: hands, desk, doorway, dashboard — the viewer is the character
- **Palette and type:** Natural light, slightly imperfect framing for honesty; caption band reserved at the bottom
- **Motion and cuts:** One continuous-feeling move per clip, cuts hidden on head turns or hand passes
- **Captions and audio:** Ambient sound first, captions in second person, no narrator explaining the joke
- **Structure:** Situation readable in frame one, one escalation, reaction beat, end on the moment viewers comment about
- **Mediums:** `live-action-look`, `real-footage`, `3d-animation`
- **Avoid:** Showing the character's face, interior shots that need complex geometry, readable screens with fake text
- **Prompt block:** "first-person POV shot, hands visible at frame edge, natural light, everyday environment, slightly imperfect handheld framing, no text"

### S07 — Mini Documentary

- **ID:** `mini-documentary`
- **Best for:** A real place, person, craft, or event in 45-60 seconds
- **Look:** Observational: wide place, hands at work, one face, one detail — real textures, no gloss
- **Palette and type:** Natural colour, soft contrast, documentary lower-third captions added in edit
- **Motion and cuts:** Slow push-ins and locked shots; cuts on action, never on a timer
- **Captions and audio:** Location ambience under a calm voice; let one natural sound play alone
- **Structure:** Place and stakes in 5 seconds, the work shown not described, one human line, closing wide that echoes the open
- **Mediums:** `real-footage`, `live-action-look`, `photo-archive`
- **Avoid:** Stock-photo gloss, narrating what is already visible, music louder than the place
- **Prompt block:** "observational documentary frame, real place and working hands, natural light, honest textures, shallow depth, calm composition, no text in frame"

### S08 — Neon Tech Demo

- **ID:** `neon-tech`
- **Best for:** Apps, gadgets, AI tools, futuristic products
- **Look:** Dark room, glowing edges, one device or interface as the hero, reflections on dark surfaces
- **Palette and type:** Near-black background, cyan/magenta or single-brand neon accent, clean sans captions
- **Motion and cuts:** Fast push-ins, screen content added in edit, cuts on taps and swipes
- **Captions and audio:** Electronic pulse under voice; UI clicks and whooshes on every interaction
- **Structure:** Problem in frame one, tap, result glowing, one surprising second use, logo-free end card
- **Mediums:** `screen-ui`, `data-viz-code`, `3d-animation`, `live-action-look`
- **Avoid:** Fake readable UI text from the generator, rainbow neon, reflections that invent extra devices
- **Prompt block:** "dark room, single glowing device hero shot, neon cyan rim light, reflections on dark glossy surface, cinematic contrast, blank screen with no text"

### S09 — Luxury Product Macro

- **ID:** `luxury-product`
- **Best for:** Premium products, watches, perfume, cars, jewellery
- **Look:** Extreme close detail, slow light sweep across surfaces, product treated like sculpture
- **Palette and type:** Deep shadows, one warm or cool accent, generous black negative space; thin elegant captions
- **Motion and cuts:** Very slow push or light move only; one reveal from darkness; no fast cuts
- **Captions and audio:** Near-silence, one soft material sound (click, pour, engine idle), sparse words
- **Structure:** Detail tease, light reveals the whole, one functional moment, still hero frame to end
- **Mediums:** `live-action-look`, `3d-animation`, `real-footage`
- **Avoid:** Busy backgrounds, hands with jewellery competing, readable brand text generated in frame
- **Prompt block:** "luxury product macro shot, dramatic single light sweep, deep black background, polished surfaces, slow cinematic reveal, no text, no logos"

### S10 — Sports Energy

- **ID:** `sports-energy`
- **Best for:** Highlights, training, challenges, athletic feats
- **Look:** Low angles, bodies at peak moment, motion blur on limbs, crowd or arena as backdrop
- **Palette and type:** Saturated kit colours against darker arena, white impact captions
- **Motion and cuts:** Fastest cuts in the catalogue, speed-ramp into the peak moment, replay the best second slower
- **Captions and audio:** Crowd swell, whistle/impact sounds, music hits synced to the feat
- **Structure:** Peak moment first, rewind to the attempt, build, feat again with the result, reaction
- **Mediums:** `real-footage`, `live-action-look`, `3d-animation`
- **Avoid:** Fake crowd close-ups, impossible physics, scoreboards with generated numbers
- **Prompt block:** "dynamic low-angle sports shot, athlete at peak action, arena lights, motion blur, saturated colours, dramatic contrast, no text"

### S11 — Dark Horror Micro-Story

- **ID:** `dark-horror`
- **Best for:** Scary stories, unsettling twists, liminal spaces
- **Look:** One dim space, one wrong detail, darkness doing most of the work
- **Palette and type:** Desaturated blue-grey, single practical light source, captions in plain white low in frame
- **Motion and cuts:** Locked shots held too long; movement only in the background or not at all
- **Captions and audio:** Room tone, distant sounds, voice drops to near-whisper; silence is the loudest tool
- **Structure:** Normal scene, one detail wrong, closer look, final frame recontextualises the first
- **Mediums:** `live-action-look`, `2d-animation`, `miniature-diorama`, `photo-archive`
- **Avoid:** Jump-scare faces every time, gore, explaining the monster, bright even lighting
- **Prompt block:** "dim unsettling room, single practical lamp, deep shadows, one subtly wrong detail, desaturated blue-grey palette, static camera, no text"

### S12 — Bright Comedy Reaction

- **ID:** `bright-comedy`
- **Best for:** Skits, reactions, everyday absurdity
- **Look:** Bright flat light, expressive performer centred, props oversized for readability
- **Palette and type:** Cheerful saturated palette, white background or simple set, huge bold captions
- **Motion and cuts:** Punch-in cuts on reactions, freeze frame on the best expression
- **Captions and audio:** Exaggerated but clean sound effects, music stops dead for the punchline
- **Structure:** Normal setup, absurd escalation, reaction held, tag line that loops
- **Mediums:** `live-action-look`, `2d-animation`, `stickman`, `clay-stop-motion`
- **Avoid:** Fake crowd laughter visuals, ten props at once, jokes that need context from another video
- **Prompt block:** "bright comedy scene, expressive performer centred, simple colourful set, one oversized prop, flat cheerful light, no text in frame"

### S13 — Kids Explainer

- **ID:** `kids-explainer`
- **Best for:** Simple science, animals, numbers, feelings for young viewers
- **Look:** Round friendly shapes, one character, one big object, everything labelled by voice not text
- **Palette and type:** Primary colours on soft pastel, thick outlines, captions in rounded bold type
- **Motion and cuts:** Gentle bounces and slides, one movement at a time, repeat the key motion twice
- **Captions and audio:** Warm slow voice, simple words, cheerful xylophone-style music kept low
- **Structure:** Hello and question, show the thing, try it together, recap song-like line, goodbye
- **Mediums:** `2d-animation`, `clay-stop-motion`, `stickman`, `3d-animation`
- **Avoid:** Fast cuts, sarcasm, scary or gross surprises, small details children must read
- **Prompt block:** "friendly rounded cartoon scene, one cute character, one big simple object, pastel background, thick clean outlines, soft bright light, no text"

### S14 — News Flash Explainer

- **ID:** `news-flash`
- **Best for:** Current events, announcements, 'what just happened'
- **Look:** Anchor-desk clarity without a fake anchor: map, object, or scene with graphic furniture added in edit
- **Palette and type:** Clean white/blue/red news palette, lower-third and ticker added in edit, never generated
- **Motion and cuts:** Steady shots, graphic wipes between facts, zoom into the map or document detail
- **Captions and audio:** Neutral fast voice, one fact per sentence, subtle news bed under
- **Structure:** Headline first, what happened, why it matters, what happens next, source line
- **Mediums:** `data-viz-code`, `photo-archive`, `screen-ui`, `live-action-look`
- **Avoid:** Invented statistics, generated newspaper text, presenting opinion as the headline
- **Prompt block:** "clean news explainer background scene, map or location wide shot, neutral daylight, space reserved for graphics, no text, no logos"

### S15 — Cinematic Mini-Film

- **ID:** `cinematic-mini-film`
- **Best for:** A complete tiny film: journey, mood, visual storytelling
- **Look:** Widescreen feeling in vertical: layered depth, motivated light, one subject on a journey
- **Palette and type:** Film palette chosen per story (teal-orange, golden, monochrome), letterbox optional, minimal captions
- **Motion and cuts:** Slow moves, cuts on motion, one shot per beat, end frame mirrors the opening
- **Captions and audio:** Score or ambience carries it; dialogue sparse or none; captions only if story needs words
- **Structure:** Image that asks a question, journey in 4-6 shots, arrival or twist, final held frame
- **Mediums:** `live-action-look`, `3d-animation`, `miniature-diorama`
- **Avoid:** Trailer-style random beauty shots with no story, mixed palettes per clip, text baked into frames
- **Prompt block:** "cinematic film frame, layered depth, motivated natural light, lone subject in a vast place, film grain, muted rich palette, no text"

### S16 — Retro Vintage Nostalgia

- **ID:** `retro-vintage`
- **Best for:** Decades, old tech, memories, 'remember when'
- **Look:** Period objects and rooms, film-photo softness, slightly faded colour
- **Palette and type:** Faded warm palette, lifted blacks, grain; captions in a period-flavoured but readable font
- **Motion and cuts:** Slow pans across objects, cuts like flipping a photo album
- **Captions and audio:** Vinyl crackle or tape hiss under period-style music, warm voice
- **Structure:** Object that unlocks the memory, three period details, then-vs-now beat, soft landing line
- **Mediums:** `photo-archive`, `live-action-look`, `miniature-diorama`, `paper-collage`
- **Avoid:** Modern objects sneaking in, readable brand labels, nostalgia for a decade shown wrong
- **Prompt block:** "vintage photograph look, period room and objects, faded warm colours, film grain, soft window light, nostalgic mood, no text"

### S17 — Calm Nature Reset

- **ID:** `calm-nature`
- **Best for:** Relaxation, scenery, slow living, satisfying weather
- **Look:** One landscape, one slow change: light, water, mist, snowfall
- **Palette and type:** Natural palette untouched, no captions or one quiet line at the end
- **Motion and cuts:** Locked or extremely slow drift; the change inside the frame is the motion
- **Captions and audio:** Natural sound only, or near-silence; no voice unless one closing line
- **Structure:** Settle in, the change happens, hold the new state, loop seamlessly
- **Mediums:** `real-footage`, `live-action-look`, `3d-animation`
- **Avoid:** Fast drone moves, saturated HDR look, text overlays shouting calm
- **Prompt block:** "serene landscape, slow natural change, soft light, mist or gentle water, locked camera, natural colours, no text, no people"

### S18 — Science Lab Bite

- **ID:** `science-lab`
- **Best for:** Experiments, reactions, 'what happens if'
- **Look:** Bench-top close-ups: glass, liquid, flame, crystals — hands in gloves, face optional
- **Palette and type:** Clean white bench, saturated liquid colours, safety-glass reflections
- **Motion and cuts:** Cut to the reaction moment, slow-motion replay of the best second
- **Captions and audio:** Fizz, bubble, and glass sounds close-miked; voice predicts before the result
- **Structure:** Prediction asked, setup in one shot, reaction, explanation in one sentence, safer repeat tease
- **Mediums:** `real-footage`, `live-action-look`, `3d-animation`, `data-viz-code`
- **Avoid:** Dangerous instructions, unlabelled chemicals presented as safe, fake measurements
- **Prompt block:** "science bench close-up, glassware with saturated coloured liquid, gloved hands, clean white background, bright even light, no text or labels"

### S19 — Food Close-Up

- **ID:** `food-closeup`
- **Best for:** Recipes in a minute, satisfying cooking, street food
- **Look:** Macro textures: steam, sizzle, cheese pull, knife work; ingredients as colour blocks
- **Palette and type:** Warm appetising light, dark or wooden surface, ingredient captions added in edit
- **Motion and cuts:** Cut on every action, one slow-motion money shot, final plate push-in
- **Captions and audio:** Sizzle and crunch ASMR-forward, voice only for amounts and timing
- **Structure:** Finished dish first, ingredients flash, three key steps, money shot, bite or serve
- **Mediums:** `real-footage`, `live-action-look`, `miniature-diorama`
- **Avoid:** Grey unappetising light, hands blocking the food, amounts only in generated text
- **Prompt block:** "macro food photography, steam rising, rich warm light, dark wooden surface, glistening textures, shallow depth of field, no text"

### S20 — True-Crime Case File

- **ID:** `true-crime-casefile`
- **Best for:** Unsolved cases, mysteries, strange disappearances
- **Look:** Evidence-board feeling: place, object, document shapes, timeline graphics added in edit
- **Palette and type:** Muted archival palette, red accent used once, typewriter-style captions added in edit
- **Motion and cuts:** Slow zooms on stills, cuts on new evidence, map or timeline built in edit
- **Captions and audio:** Measured serious voice, low pulse music, pauses before key facts
- **Structure:** The strange fact first, timeline in three beats, the detail that does not fit, open question ending
- **Mediums:** `photo-archive`, `data-viz-code`, `live-action-look`, `paper-collage`
- **Avoid:** Accusing real people without sources, generated documents with fake readable text, gore
- **Prompt block:** "muted archival scene, empty location at dusk, evidence-object close-up, desaturated palette with one red accent, slow zoom, no text"
