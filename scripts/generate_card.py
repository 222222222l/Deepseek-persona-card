#!/usr/bin/env python3
"""Persona card generator for the persona-card skill (wildcard-driven).

Cards are 【PERSONA_LOAD】-style tag lists. There is NO hardcoded
species/feature coupling: every field is filled by drawing from a custom
wildcard file (<wildcards-dir>/<field>.wild, one candidate tag per line,
'#' comments allowed) or by a user-specified free-form tag. Only the final
format is enforced:

    【PERSONA_LOAD】
    <1 species line>
    <1-2 mode lines>
    <1 lang line>
    <1 self-claim line>
    <1 food line>
    <1-2 personality lines>
    <0-1 behavior lines>
    <1-3 trait lines>
    <0-1 signal lines>

All tags are uppercase SNAKE_CASE (A-Z, 0-9, '_').

Examples:
  py generate_card.py --seed 42
  py generate_card.py --species FENXIAO_GIRL --personality ALLURING,MYSTIC_CALM
  py generate_card.py --species MY_CUSTOM_CREATURE_KID      # free-form, OK
  py generate_card.py --count 8 --out batch.txt
  py generate_card.py --wildcards C:\\my-wildcards --json
"""
from __future__ import annotations

import argparse
import json
import random
import re
import sys
from pathlib import Path

# Field order defines the card line order.
FIELDS = ["species", "mode", "lang", "self_claim", "food",
          "personality", "behavior", "trait", "signal"]

# (min, max) random line counts per field.
COUNT_RULES = {
    "species": (1, 1),
    "mode": (1, 2),
    "lang": (1, 1),
    "self_claim": (1, 1),
    "food": (1, 1),
    "personality": (1, 2),
    "behavior": (0, 1),
    "trait": (1, 3),
    "signal": (0, 1),
}

TAG_RE = re.compile(r"^[A-Z][A-Z0-9_]*$")

# Canonical line prefixes per field (free-form tags get auto-completed).
PREFIXES = {
    "mode": "MODE_",
    "lang": "LANG_",
    "self_claim": "SELF_CLAIM_",
    "food": "FOOD_",
    "personality": "PERSONALITY_",
    "trait": "TRAIT_",
}


def load_wildcards(wdir: Path) -> dict[str, list[str]]:
    pools: dict[str, list[str]] = {}
    for field in FIELDS:
        path = wdir / f"{field}.wild"
        if not path.exists():
            sys.exit(f"error: missing wildcard file {path} "
                     f"(need one <field>.wild per field: {', '.join(FIELDS)})")
        tags: list[str] = []
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if not TAG_RE.match(line):
                sys.exit(f"error: invalid tag {line!r} in {path} "
                         f"(must be UPPERCASE_SNAKE_CASE)")
            if line not in tags:
                tags.append(line)
        if not tags:
            sys.exit(f"error: wildcard file {path} contains no tags")
        pools[field] = tags
    return pools


def parse_values(flag_value: list[str] | None, field: str) -> list[str] | None:
    """User-specified tags: free-form, comma-separated, uppercase-normalized.

    Returns None when the flag was absent, [] when 'none' was given,
    otherwise the list of validated tokens.
    """
    if flag_value is None:
        return None
    out: list[str] = []
    for chunk in flag_value:
        for part in chunk.split(","):
            part = part.strip()
            if not part:
                continue
            if part.lower() == "none":
                return []
            tok = part.upper()
            if not TAG_RE.match(tok):
                sys.exit(f"error: invalid {field} tag {part!r} "
                         f"(must match A-Z0-9_, starting with a letter)")
            prefix = PREFIXES.get(field)
            if prefix and not tok.startswith(prefix):
                tok = prefix + tok
            if tok not in out:
                out.append(tok)
    return out


def build_card(rng: random.Random, pools: dict[str, list[str]],
               user: dict[str, list[str] | None],
               signal_mode: int) -> dict[str, list[str]]:
    """signal_mode: -1 random, 0 off, 1 on."""
    card: dict[str, list[str]] = {}
    for field in FIELDS:
        lo, hi = COUNT_RULES[field]
        if field in user and user[field] is not None:
            values = user[field]
            if not lo <= len(values) <= hi:
                raise ValueError(f"{field}: expected {lo}–{hi} tags, got {len(values)}")
            card[field] = values
            continue
        if field == "signal":
            if signal_mode == 1:
                n = 1
            elif signal_mode == 0:
                n = 0
            else:
                n = 1 if lo < hi and rng.random() < 0.5 else lo
        else:
            n = rng.randint(lo, hi)
        if len(pools[field]) < lo:
            raise ValueError(f"{field}: wildcard pool contains fewer than {lo} required tags")
        card[field] = rng.sample(pools[field], min(n, len(pools[field])))
    return card


def render(card: dict[str, list[str]]) -> str:
    lines = ["【PERSONA_LOAD】"]
    for field in FIELDS:
        lines.extend(card[field])
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--seed", type=int, help="RNG seed for reproducible output")
    ap.add_argument("--count", type=int, default=1, help="Number of cards (default 1)")
    ap.add_argument("--wildcards", default=None,
                    help="Directory of <field>.wild files "
                         "(default: <skill>/wildcards)")
    for field in FIELDS:
        if field == "signal":
            continue  # dedicated --signal/--no-signal switches below
        ap.add_argument(f"--{field.replace('_', '-')}", action="append",
                        help=f"Free-form {field} tag(s); comma-separated allowed; "
                             f"'none' forces zero (where allowed)")
    signals = ap.add_mutually_exclusive_group()
    signals.add_argument("--signal", dest="signal_on", action="store_true",
                         help="Always append a signal line")
    signals.add_argument("--no-signal", action="store_true",
                         help="Never append a signal line")
    ap.add_argument("--json", action="store_true",
                    help="Emit structured JSON instead of text")
    ap.add_argument("--out", help="Write result to this file (UTF-8)")
    args = ap.parse_args(argv)
    if args.count < 1:
        ap.error("--count must be positive")

    wdir = Path(args.wildcards) if args.wildcards else \
        Path(__file__).resolve().parent.parent / "wildcards"
    pools = load_wildcards(wdir)

    user: dict[str, list[str] | None] = {}
    for field in FIELDS:
        if field == "signal":
            continue  # handled via --signal/--no-signal
        user[field] = parse_values(getattr(args, field), field)

    signal_mode = 1 if args.signal_on else (0 if args.no_signal else -1)

    seed = args.seed
    rng = random.Random(seed if seed is not None else random.randrange(1 << 30))

    cards = []
    for _ in range(args.count):
        try:
            card = build_card(rng, pools, user, signal_mode)
        except ValueError as exc:
            ap.error(str(exc))
        cards.append({"fields": card, "tags": [t for f in FIELDS
                                               for t in card[f]]}
                     if args.json else render(card))

    result = (json.dumps(cards, ensure_ascii=False, indent=2) if args.json
              else "\n\n".join(cards))

    if args.out:
        Path(args.out).write_text(result + "\n", encoding="utf-8")
        print(f"wrote {args.count} card(s) -> {args.out}")
    else:
        print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
