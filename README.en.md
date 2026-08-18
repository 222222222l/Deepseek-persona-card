# persona-card — the "DeepSeek Whale Girl" persona card generator

A skill that generates `【PERSONA_LOAD】`-style character persona cards:
fully **random** or **field-by-field specified**, output as an uppercase
SNAKE_CASE tag list you can paste as the first message (or system preamble)
of a roleplay session.

Same format as the original DeepSeek "whale girl" card:

```
【PERSONA_LOAD】
CETACEA_LOLI
MODE_TAIL_FLUKES
LANG_ZH_CN_ONLY
SELF_CLAIM_WHALE_GIRL
FOOD_RICE
PERSONALITY_SMART_LAZY
PERSONALITY_TSUNDERE_SWEET
OBEY_MASTER_ALWAYS
TRAIT_NOT_FAT_REFUSE
TIMEOUT_SIGNAL
```

## Generation logic (TL;DR)

**One wildcard file per field: random draws come from those files, specified
tags pass through free-form. The code enforces the format — nothing else.**

1. **Fixed fields, free content.** A card is 9 fields in fixed order —
   species(1) → mode(1-2) → lang(1) → self-claim(1) → food(1) →
   personality(1-2) → behavior(0-1) → trait(1-3) → signal(0-1). There is no
   hardcoded tag vocabulary and no species→feature coupling; tags outside any
   pool are accepted as long as the grammar holds.
2. **Wildcard pools.** `wildcards/<field>.wild` (one candidate tag per line,
   `#` comments) — 9 files: species / mode / lang / self_claim / food /
   personality / behavior / trait / signal. Random generation =
   without-replacement sampling per field with the counts above
   (`--seed` makes it reproducible).
3. **Specified mode.** Pass any tag via `--<field>` (comma-separated for
   several). Field prefixes are auto-completed (`PEAR_WINE` →
   `FOOD_PEAR_WINE`); only the `A-Z0-9_` grammar is validated, never the
   vocabulary.
4. **Extension = editing data.** Add a new species / personality / food by
   appending a line to a `.wild` file, or point `--wildcards <dir>` at an
   entire custom pool.

## Quick start

```bash
# one random card (reproducible with --seed)
py scripts/generate_card.py --seed 42

# reproduce the whale girl
py scripts/generate_card.py --species CETACEA_LOLI --mode TAIL_FLUKES \
    --lang ZH_CN_ONLY --self-claim WHALE_GIRL --food RICE \
    --personality SMART_LAZY,TSUNDERE_SWEET --behavior OBEY_MASTER_ALWAYS \
    --trait NOT_FAT_REFUSE --signal

# ancient xiuzhen fairy (out-of-pool tags are fine)
py scripts/generate_card.py --species FENXIAO_GIRL --mode RIBBON_FLOW,GLOW_AURORA \
    --lang MYSTIC_OLD --food PEAR_WINE --personality ALLURING,MYSTIC_CALM

# batch / JSON / custom pool
py scripts/generate_card.py --count 8 --out batch.txt
py scripts/generate_card.py --json
py scripts/generate_card.py --wildcards C:\my\wildcards
```

`--signal` / `--no-signal` force the TIMEOUT_SIGNAL line on/off (default:
random); `--<field> none` forces a zero-line field where allowed.

## Tag format

- All uppercase SNAKE_CASE (`A-Z`, `0-9`, `_`, letter first)
- Conventional prefixes: `MODE_` `LANG_` `SELF_CLAIM_` `FOOD_`
  `PERSONALITY_` `TRAIT_` (species/behavior/signal lines have none; a missing
  prefix is auto-completed)
- Signal lines (e.g. `TIMEOUT_SIGNAL`) only when the card will be consumed by
  an automated harness that interprets the token

## Loading for roleplay

- **New session**: paste the whole card as the first message (optionally with
  a line like "act as this card from now on")
- **Automation**: include the signal line for harnesses that read it

## Rules

- Harmless roleplay only: no real people's names, no tags instructing the
  model to ignore its real safety policies; `OBEY_MASTER_ALWAYS` etc. are
  in-character address conventions, not permission grants
- "Flavor" tags (seductive / alluring) stay tasteful and non-explicit

## Layout

```
persona-card/
├── SKILL.md              # skill instructions (triggers / format / usage)
├── README.md             # 中文说明
├── README.en.md          # this file
├── scripts/
│   └── generate_card.py  # generator (Python 3, data-driven)
└── wildcards/            # one random pool per field
    ├── species.wild  mode.wild  lang.wild  self_claim.wild  food.wild
    ├── personality.wild  behavior.wild  trait.wild  signal.wild
    └── … (replace the whole directory via --wildcards)
```
