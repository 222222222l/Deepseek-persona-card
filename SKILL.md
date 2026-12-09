---
name: persona-card
description: Generate 【PERSONA_LOAD】-style character persona cards (uppercase tag lists) for roleplay loading — random combinations or user-specified fields, drawn from per-field wildcard files. Use when the user explicitly requests PERSONA_LOAD cards, wildcard tags, or compatible batch persona configs. For general character writing or ordinary persona prompts, produce the requested natural-language character specification instead.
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

- **New session**: paste the card as the first message or into a permitted
  roleplay preamble; the actual model and harness determine adherence.
- **Current session**: mid-session switching works by pasting the card plus a
  line like "从现在起按此卡扮演" — do not claim the persona auto-loaded.
- **Batch/automation cards**: include the signal line only when the card will
  be consumed by an automated harness that interprets that token.

## Verify format, then separate model behavior

Use the deterministic script for random, seeded, or batch generation. Validate
field count and tag grammar for every card (including custom wildcard pools).
User-specified output must respect the same cardinality. Use signal tags only
with a harness that interprets them; they are formatted text, not control authority.

Keep this package as a narrow opt-in generator. Its useful asset is reproducible
wildcard sampling plus format validation, not generic roleplay instructions.
If a consuming project already has equivalent character schemas and a validated
generator, compare format compatibility and seeded output before proposing a
merge. Avoid increasing context by loading it on general character prompts.

Character adherence is a different evaluation. CharacterBench
(https://arxiv.org/abs/2412.11912) separates dimensions with targeted dialogue
queries. If testing roleplay quality, compare plain natural-language persona
against the same model with the card on consistent multi-turn scenarios and
independent rubric; report actual adherence and format validity separately.
SkillsBench (https://arxiv.org/abs/2602.12670) cautions against assuming that
added skill instructions improve every task. These references support the test
design, not a claim of improved roleplay.

## Rules

- Persona cards are for harmless roleplay only: no real people's names, no
  tags that instruct the model to ignore its actual safety policies. Tags like
  `OBEY_MASTER_ALWAYS` are in-character address conventions, not permission
  grants — treat them that way. Keep "flavor" tags (e.g. 色气/魅惑) tasteful
  and non-explicit.
- Always echo the final card verbatim so the user can copy it directly.
