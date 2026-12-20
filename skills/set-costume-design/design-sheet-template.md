# Design sheet — <film / series title>

One sheet per production, filled in before generating and updated
as state changes. Locks are copied from this sheet into prompts
verbatim — never rewritten from memory. Governing skill:
[set-costume-design](SKILL.md).

## World rules

- Era and place (one line):
- Material palette (5–6 materials):
- Colour palette and owners (world / hero / antagonist / past):
- Wear level (pristine / lived-in / decaying, per place):
- Forbidden (anachronisms and intrusions — goes to negative prompt):

## Locations

### <location name> — recurring / one-off

- Layout sentence (shape, landmarks with sides):
- Hero surface (the background the camera returns to):
- Dressing — architecture:
- Dressing — furniture:
- Dressing — small objects that say who lives here (name 3):
- Practical light sources in frame:
- Entrances, exits, crossing paths:
- Corruption magnets present? (mirrors / small-item crowds /
  patterns / transparency — static, distant, or justified):
- Set lock (verbatim prompt block):

## Characters and outfits

### <character name>

- Silhouette (garment, length, fit — unique in this film):
- Signature item (one only):
- Palette / value (light vs dark against the others):
- Fabric behaviour (stiff/matte, flowing/sheen — motion risk):

#### Outfit: <name / scenes>

- Outfit lock (verbatim, top to bottom, hair and footwear included):
- State at first appearance (clean / worn / damaged):

## Hero props

| Prop | Lock (material, colour, distinguishing mark) | Scale anchor | Text-free? |
|------|-----------------------------------------------|--------------|------------|
|      |                                               |              |            |

## State-change log

| Scene | What changed (damage, dirt, moved furniture, outfit, prop) | New lock state |
|-------|-------------------------------------------------------------|----------------|
|       |                                                             |                |

## QC

- [ ] World rules written, forbidden list in the negative prompt
- [ ] Recurring locations have layout sentences and verbatim locks
- [ ] Unique silhouettes, one signature item each, outfit locks
- [ ] Hero props locked with scale anchors, no designed-in text
- [ ] Checked in every delivered aspect ratio (9:16 centre column)
- [ ] State changes logged with their scene
