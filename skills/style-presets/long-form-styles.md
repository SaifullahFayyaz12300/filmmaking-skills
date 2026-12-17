# Long-form styles — 20 presets

Twenty launch presets for horizontal long-form (16:9, roughly
3–30 minutes). Pick one style, then pick a medium from
[medium-options.md](medium-options.md) — style is the look and
rhythm, medium is how it is made. Every preset is universal: any
topic, any genre, any model or tool. Copy the preset's prompt
block into your generation or code-video brief, then lock it —
the same block, verbatim, in every clip (see
[../continuity-supervisor/](../continuity-supervisor/)).

Long-form rules that apply to every preset below: chapters with
a reason to stay (see [../pacing/](../pacing/)), re-hooks at
chapter boundaries (see [../hook-writing/](../hook-writing/)),
one palette and caption system for the whole video, breathing
room after peaks, and an ending that answers the opening
question instead of trailing off.

Add your own preset with
[style-card-template.md](style-card-template.md) — keep the same
fields so `tools/check_styles.py` can validate it.

## The 20 long-form presets

### L01 — Documentary Deep Dive

- **ID:** `documentary-deep-dive`
- **Best for:** Investigating a place, craft, subculture, or event at length
- **Look:** Observational realism: establishing wides, working hands, interviews, archival inserts
- **Palette and type:** Natural colour per location, consistent caption/lower-third system across chapters
- **Motion and cuts:** Patient shots, chapter title cards, cuts on action and completed thoughts
- **Captions and audio:** Location ambience as a bed, calm narration, interview audio clean and centred
- **Structure:** Cold-open scene, question, chapters that each answer part of it, return to the opening place changed
- **Mediums:** `real-footage`, `live-action-look`, `photo-archive`
- **Avoid:** Narration describing the visible, glossy stock inserts, music covering location sound
- **Prompt block:** "observational documentary frame, real place and people at work, natural light, honest texture, layered depth, no text in frame"

### L02 — Cinematic Film

- **ID:** `cinematic-film`
- **Best for:** Narrative short or feature-style story told in images
- **Look:** Motivated light, layered depth, consistent lens feel, production design over decoration
- **Palette and type:** One locked film palette with per-act shifts planned in advance; minimal on-screen text
- **Motion and cuts:** Shot grammar: master, coverage, inserts; moves motivated by emotion, cuts on motion
- **Captions and audio:** Score with themes, dialogue recorded clean, silence used as a scene tool
- **Structure:** Three acts with a visual motif that changes meaning; ending image answers the opening image
- **Mediums:** `live-action-look`, `3d-animation`, `miniature-diorama`
- **Avoid:** Random beauty shots, palette drift between clips, coverage the generator cannot hold
- **Prompt block:** "cinematic film frame, motivated light, layered foreground and background, consistent muted palette, film grain, no text"

### L03 — Minimal Corporate

- **ID:** `minimal-corporate`
- **Best for:** Company stories, product explainers, B2B trust-building
- **Look:** Clean spaces, one idea per frame, generous white space, people as calm professionals
- **Palette and type:** White/light grey base, one brand accent, precise sans typography added in edit
- **Motion and cuts:** Smooth slides and fades, diagram builds step by step, no whip cuts
- **Captions and audio:** Confident measured voice, light corporate music bed, UI sounds restrained
- **Structure:** Problem, cost of the problem, solution shown in use, proof, calm call to action
- **Mediums:** `data-viz-code`, `screen-ui`, `live-action-look`, `2d-animation`
- **Avoid:** Fake dashboards with generated numbers, buzzword captions, stock-smile overload
- **Prompt block:** "minimal corporate scene, bright clean office, one professional subject, generous white space, soft even light, single accent colour, no text"

### L04 — Science Lab Long-Form

- **ID:** `science-lab-long`
- **Best for:** Full experiments, engineering builds, deep explanations
- **Look:** Bench and workshop clarity: apparatus readable, measurements shown as edit-added graphics
- **Palette and type:** Clean whites and steel, saturated reaction colours, diagram palette consistent throughout
- **Motion and cuts:** Real-time key steps, timelapse for waits, replay analysis with overlays
- **Captions and audio:** Close-miked process sounds, precise narration, numbers spoken and shown
- **Structure:** Question and prediction, build/setup, test, result analysis, what to try next
- **Mediums:** `real-footage`, `data-viz-code`, `3d-animation`, `screen-ui`
- **Avoid:** Skipping the failed attempt, unsafe steps without warnings, unreadable instruments
- **Prompt block:** "science laboratory wide shot, apparatus on bench, bright even light, clean steel and glass, space for diagram overlays, no text or labels"

### L05 — History Archive

- **ID:** `history-archive`
- **Best for:** Historical events, biographies, how the past really looked
- **Look:** Archival-photo feeling, maps, documents as shapes, re-enactment kept clearly stylised
- **Palette and type:** Sepia/faded archival palette, modern segments in clean colour to mark the present
- **Motion and cuts:** Slow zooms on stills, map animations built in edit, chapter cards with dates
- **Captions and audio:** Measured narration, period-flavoured music, archival audio where honestly available
- **Structure:** Hook from the strangest true detail, timeline chapters, turning point, legacy in the present
- **Mediums:** `photo-archive`, `data-viz-code`, `paper-collage`, `live-action-look`
- **Avoid:** Generated 'photos' passed off as real archive, fake readable documents, anachronisms
- **Prompt block:** "archival photograph look, period scene, faded sepia palette, film grain and vignette, dignified composition, no text"

### L06 — Finance & Charts

- **ID:** `finance-charts`
- **Best for:** Markets, business breakdowns, money education
- **Look:** Charts as the hero: one chart builds at a time, presenter or voice guides the eye
- **Palette and type:** Dark or white clean base, green/red used only for direction, tabular numerals in edit graphics
- **Motion and cuts:** Chart line draws on, annotations pop in order, cutaways to the real-world subject
- **Captions and audio:** Clear paced voice, subtle tick/confirmation sounds, no hype music
- **Structure:** Claim, chart evidence, mechanism, counter-argument, what to watch next
- **Mediums:** `data-viz-code`, `screen-ui`, `2d-animation`
- **Avoid:** Invented numbers, generated chart text, advice presented as certainty
- **Prompt block:** "clean financial chart background, dark minimal studio, single glowing line graph shape without numbers, space for data overlays, no text"

### L07 — Travel Journey

- **ID:** `travel-journey`
- **Best for:** Trips, routes, places explored over days
- **Look:** Geography as story: arrival, streets, food, people, departure; map progress in edit
- **Palette and type:** Natural colour per place, consistent caption style, golden-hour bookends
- **Motion and cuts:** Journey cuts on movement (doors, roads, stairs), chapter per place
- **Captions and audio:** Street ambience, local music flavour, narration sparse and personal
- **Structure:** Why this route, each place one discovery, a setback, arrival that reframes the start
- **Mediums:** `real-footage`, `live-action-look`, `photo-archive`
- **Avoid:** Drone-only montages, every place looking the same, generated signs with fake text
- **Prompt block:** "travel documentary frame, street scene with local character, golden light, layered depth, sense of journey, no text or signs"

### L08 — Food Craft

- **ID:** `food-craft`
- **Best for:** Cooking mastery, restaurant stories, ingredient journeys
- **Look:** Hands, fire, steam, markets; the dish built in acts like a story
- **Palette and type:** Warm practical light, dark surfaces, ingredient colours saturated honestly
- **Motion and cuts:** Process in real order, timelapse only for waits, final tasting held
- **Captions and audio:** Kitchen ASMR bed, chef voice or narration, amounts spoken and captioned
- **Structure:** The dish promised, ingredient hunt, technique chapters, plating, verdict
- **Mediums:** `real-footage`, `live-action-look`, `miniature-diorama`
- **Avoid:** Skipping quantities, grey light, generated recipe text in frame
- **Prompt block:** "craft cooking scene, hands working over fire and steam, warm practical light, dark rustic surface, rich textures, no text"

### L09 — Gaming Quest

- **ID:** `gaming-quest`
- **Best for:** Gameplay stories, challenges, lore, speedruns
- **Look:** Game world as place: HUD kept, facecam optional and small, chapters as quest stages
- **Palette and type:** Game's own palette respected, caption style matched but readable, no extra neon
- **Motion and cuts:** Cuts on deaths/wins, progress bar or counter in edit, replays for key moments
- **Captions and audio:** Game audio present under commentary, reaction moments uncut
- **Structure:** Goal stated, attempts escalate, near-miss, final attempt, result and next quest tease
- **Mediums:** `screen-ui`, `data-viz-code`, `3d-animation`
- **Avoid:** Copyrighted cutscenes as filler, fake HUD numbers, commentary drowning game audio
- **Prompt block:** "video game world scene, character in a vast environment, HUD-free clean frame, dramatic game lighting, no text"

### L10 — Romance Drama

- **ID:** `romance-drama`
- **Best for:** Love stories, relationships, emotional arcs
- **Look:** Two people, shared light, distance closing across scenes; objects that carry meaning
- **Palette and type:** Warm soft palette, shallow depth, gentle contrast; captions minimal
- **Motion and cuts:** Longer takes, eyeline matches, scenes end one beat after the feeling lands
- **Captions and audio:** Piano/strings sparse, dialogue intimate and close, silence between lines kept
- **Structure:** Meet with friction, shared ritual, rupture, choice, final image echoing the meet
- **Mediums:** `live-action-look`, `2d-animation`, `miniature-diorama`
- **Avoid:** Fake crowd romance scenes, faces in extreme close-up the generator cannot hold, melodrama music
- **Prompt block:** "romantic drama frame, two figures in warm window light, shallow depth of field, soft warm palette, intimate composition, no text"

### L11 — True-Crime Investigation

- **ID:** `true-crime-investigation`
- **Best for:** Cases examined in depth with timelines and evidence
- **Look:** Places as they are now, evidence objects, timeline and map graphics built in edit
- **Palette and type:** Muted desaturated palette, single red accent, document shapes without fake text
- **Motion and cuts:** Chapter structure, slow zooms, timeline rebuilds as facts arrive
- **Captions and audio:** Serious measured narration, low pulse score, sourced facts separated from theory by tone
- **Structure:** The case in one strange fact, timeline, suspects/theories weighed, what remains unknown
- **Mediums:** `photo-archive`, `data-viz-code`, `live-action-look`, `paper-collage`
- **Avoid:** Naming guilt without sources, generated evidence text, sensational re-enactment
- **Prompt block:** "muted investigation scene, empty location, evidence object close-up, desaturated palette, one red accent, no text"

### L12 — Dark Horror Long-Form

- **ID:** `dark-horror-long`
- **Best for:** Horror stories, haunted places, slow dread
- **Look:** One location learned by heart, then violated; darkness and off-screen space as cast members
- **Palette and type:** Blue-grey desaturation, practical light sources only, blacks kept truly black
- **Motion and cuts:** Long locked takes, sound-led cuts, scares spaced and earned
- **Captions and audio:** Room tone and distant sound design, score minimal, silence before every scare
- **Structure:** Normal established, wrongness creeps, rules of the threat learned, confrontation, lingering final frame
- **Mediums:** `live-action-look`, `miniature-diorama`, `2d-animation`
- **Avoid:** Jump scares on a timer, explaining everything, bright filler scenes
- **Prompt block:** "dark horror interior, single practical light, deep black shadows, empty doorway as focal point, desaturated blue-grey, no text"

### L13 — Bright Comedy Long-Form

- **ID:** `bright-comedy-long`
- **Best for:** Sketch shows, comedy series, ensemble humour
- **Look:** Bright readable sets, performers playing to camera or each other, props as joke machines
- **Palette and type:** Saturated cheerful palette, consistent set colours per recurring location
- **Motion and cuts:** Setup-punchline cutting rhythm, reaction holds, callbacks edited as rhymes
- **Captions and audio:** Clean dialogue, sound effects precise, music only as punctuation
- **Structure:** Cold-open joke, escalating sketches or one story, callback payoff, tag
- **Mediums:** `live-action-look`, `2d-animation`, `clay-stop-motion`, `stickman`
- **Avoid:** Laugh-track visuals, jokes needing prior videos, ten characters the generator must track
- **Prompt block:** "bright comedy set, expressive performers, simple colourful background, oversized prop, flat cheerful light, no text in frame"

### L14 — Kids Learning Adventure

- **ID:** `kids-learning-long`
- **Best for:** Educational series, songs, gentle adventures for children
- **Look:** Round shapes, recurring friendly cast, one clear goal per episode
- **Palette and type:** Pastel primaries, thick outlines, big rounded captions for early readers
- **Motion and cuts:** Gentle pacing, repetition with variation, songs as chapter breaks
- **Captions and audio:** Warm clear voices, simple vocabulary, music that teaches (counting, colours)
- **Structure:** Hello song or greeting, problem, try-fail-learn, success recap, goodbye ritual
- **Mediums:** `2d-animation`, `clay-stop-motion`, `3d-animation`, `stickman`
- **Avoid:** Fast cutting, sarcasm, product-push segments, scary cliffhangers
- **Prompt block:** "friendly rounded cartoon world, cute recurring characters, pastel colours, thick clean outlines, soft bright light, no text"

### L15 — News Investigation

- **ID:** `news-investigation`
- **Best for:** Explainers and investigations into current issues
- **Look:** Evidence-first visuals: places, data, documents as shapes, expert framing
- **Palette and type:** Clean news palette, consistent graphic system, dates and sources in edit graphics
- **Motion and cuts:** Chapters per question, graphics build step by step, field segments grounded in place
- **Captions and audio:** Neutral authoritative narration, natural sound under field scenes
- **Structure:** Headline question, what is known, what is claimed, evidence weighed, what to watch
- **Mediums:** `data-viz-code`, `photo-archive`, `screen-ui`, `real-footage`
- **Avoid:** Opinion as headline, invented statistics, generated document text
- **Prompt block:** "clean investigative scene, location wide shot with space for graphics, neutral daylight, serious composition, no text, no logos"

### L16 — Luxury Brand Film

- **ID:** `luxury-brand-film`
- **Best for:** Premium brands, craftsmanship, heritage stories
- **Look:** Craft hands, materials, architecture; product as the final reveal, not the opening
- **Palette and type:** Deep shadows, warm accent, black negative space; thin elegant typography in edit
- **Motion and cuts:** Slow deliberate moves, match cuts on craft actions, long final hero hold
- **Captions and audio:** Material sounds close-miked, sparse narration or none, score restrained
- **Structure:** Heritage or material, craft chapters, the making of one piece, hero reveal
- **Mediums:** `live-action-look`, `real-footage`, `3d-animation`, `miniature-diorama`
- **Avoid:** Logo text generated in frame, busy luxury clichés, fast cuts
- **Prompt block:** "luxury craftsmanship scene, hands shaping fine material, dramatic single light, deep black background, polished textures, no text, no logos"

### L17 — Sports Story

- **ID:** `sports-story`
- **Best for:** Athlete journeys, rivalries, seasons, comebacks
- **Look:** Arena scale plus intimate training detail; scoreboard graphics built in edit
- **Palette and type:** Saturated kit colours, darker arenas, consistent stat graphic system
- **Motion and cuts:** Match rhythm intercut with quiet preparation, chapters per turning point
- **Captions and audio:** Crowd bed, commentary sparingly, training sounds intimate
- **Structure:** The stakes, the setback, the rebuild, the contest, the result and its cost
- **Mediums:** `real-footage`, `live-action-look`, `photo-archive`
- **Avoid:** Fake crowd faces, invented statistics, highlight-only storytelling
- **Prompt block:** "sports documentary frame, athlete training in dramatic arena light, saturated colours, motion and effort, no text"

### L18 — Calm Nature Essay

- **ID:** `calm-nature-essay`
- **Best for:** Slow nature, seasons, reflective visual essays
- **Look:** Landscapes in sequence, one species or place followed, weather as plot
- **Palette and type:** Natural palette, no saturation push, minimal captions
- **Motion and cuts:** Long takes, seasonal chapter cards, cuts on light change
- **Captions and audio:** Natural sound forward, sparse reflective narration, long silences kept
- **Structure:** Arrival in the place, cycles observed, one change that matters, departure or loop
- **Mediums:** `real-footage`, `live-action-look`, `3d-animation`
- **Avoid:** Drone-showreel pacing, HDR saturation, narration filling every second
- **Prompt block:** "serene nature essay frame, vast landscape with changing light, natural colours, locked camera, sense of scale and calm, no text"

### L19 — Retro Vintage Long-Form

- **ID:** `retro-vintage-long`
- **Best for:** Decade deep-dives, lost media, design history
- **Look:** Period rooms and objects, archive-photo treatment, modern host segments clearly separated
- **Palette and type:** Faded warm archival palette vs clean modern colour; grain and lifted blacks
- **Motion and cuts:** Photo-album pans, chapter cards per year or theme, then-vs-now matches
- **Captions and audio:** Period music flavour, vinyl/tape texture, warm narration
- **Structure:** Object that opens the decade, chapters of daily life, what changed, what we kept
- **Mediums:** `photo-archive`, `paper-collage`, `miniature-diorama`, `live-action-look`
- **Avoid:** Anachronistic objects, fake readable labels, nostalgia without facts
- **Prompt block:** "vintage interior scene, period objects and furniture, faded warm palette, film grain, soft window light, no text"

### L20 — Stickman Long Story

- **ID:** `stickman-long-story`
- **Best for:** Full stories, history, and explainers in stickman form
- **Look:** Bare stage storytelling: figures, minimal props, scene changes by redraw
- **Palette and type:** Off-white ground, black line, one accent colour per chapter; bold captions
- **Motion and cuts:** Chapter cards, pose-to-pose cuts, recurring visual motifs for callbacks
- **Captions and audio:** Narration carries story, simple sound effects, music per chapter mood
- **Structure:** Hook scene, chapters with escalating stakes, motif payoff, ending that mirrors the opening drawing
- **Mediums:** `stickman`, `whiteboard`, `2d-animation`, `paper-collage`
- **Avoid:** Detail creep, realistic faces, scenes needing crowds or complex machinery
- **Prompt block:** "minimal stickman story scene, black stick figures on plain off-white background, one accent-coloured prop, bold clean lines, empty space, no text in frame"
