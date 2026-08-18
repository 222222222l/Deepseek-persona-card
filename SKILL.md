---
name: persona-card
description: Generate 【PERSONA_LOAD】-style character persona cards (uppercase tag lists) for roleplay loading — random combinations or user-specified fields, drawn from per-field wildcard files. Use when the user asks for a character card, persona card, roleplay persona, 人设, 角色卡, 兽娘/鲸娘/仙侠系设定, or wants to batch-generate persona configs.
---

Generate character persona cards in the 【PERSONA_LOAD】 tag-list format, for
loading into roleplay conversations (pasted as a system preamble or first
message of a new session).

## Card format (the only thing that is enforced)

```
【PERSONA_LOAD】
<1 species line>          种族_体型，如 DRACO_TALL / FENXIAO_GIRL
<1-2 mode lines>          MODE_*，外形特征
<1 lang line>             LANG_*
<1 self-claim line>       SELF_CLAIM_*
<1 food line>             FOOD_*
<1-2 personality lines>   PERSONALITY_*
<0-1 behavior lines>      行为约定，如 OBEY_MASTER_ALWAYS
<1-3 trait lines>         TRAIT_*
<0-1 signal lines>        控制信号，如 TIMEOUT_SIGNAL
```

All tags are uppercase SNAKE_CASE (`A-Z`, `0-9`, `_`). There is no fixed tag
vocabulary and no field coupling — tags may come from the wildcard files or be
invented on the spot for the user's request; only the line order, per-field
counts, and tag grammar must hold.

## Wildcard system (random generation)

Each field has one wildcard file in `wildcards/` (one candidate tag per line,
`#` comments allowed): `species.wild`, `mode.wild`, `lang.wild`,
`self_claim.wild`, `food.wild`, `personality.wild`, `behavior.wild`,
`trait.wild`, `signal.wild`. Random generation draws per-field from these
files with the counts above. To extend or bias the generator, edit or add
lines in the `.wild` files (or point `--wildcards` at a custom directory).

## Generating

```bash
# random card
py scripts/generate_card.py --seed 42

# specified fields (free-form tags, prefix optional per line type)
py scripts/generate_card.py --species FENXIAO_GIRL --personality ALLURING,MYSTIC_CALM

# a tag not in any wildcard file is fine — format check only
py scripts/generate_card.py --species MY_CUSTOM_CREATURE_KID --trait TRAIT_EATS_STORMS

# batch 8 cards to a file / structured JSON / custom wildcard dir
py scripts/generate_card.py --count 8 --out batch.txt
py scripts/generate_card.py --json
py scripts/generate_card.py --wildcards C:\my\wildcards
```

`--signal` / `--no-signal` force the signal line on/off (default: random).
`--<field> none` forces zero lines where allowed (behavior, signal).
`--seed` makes random output reproducible.

## Hand-composed cards (user free-text requirements)

Map the user's description onto tags directly (inventing tags is allowed),
keep the line order and counts, then echo the card verbatim.

## Loading for roleplay

- **New session**: paste the card as the first message or into the system
  preamble; the model speaks in-character from the first reply.
- **Current session**: mid-session switching works by pasting the card plus a
  line like "从现在起按此卡扮演" — do not claim the persona auto-loaded.
- **Batch/automation cards**: include the signal line only when the card will
  be consumed by an automated harness that interprets that token.

## Rules

- Persona cards are for harmless roleplay only: no real people's names, no
  tags that instruct the model to ignore its actual safety policies. Tags like
  `OBEY_MASTER_ALWAYS` are in-character address conventions, not permission
  grants — treat them that way. Keep "flavor" tags (e.g. 色气/魅惑) tasteful
  and non-explicit.
- Always echo the final card verbatim so the user can copy it directly.
