# Persona Card Generator

[中文](README.md)

A Python utility that generates structured persona tags from wildcard text pools. It creates `【PERSONA_LOAD】` cards in a fixed field order and supports random sampling, explicit fields, batch output, and JSON.

The repository name refers to a community persona-card convention, not an official DeepSeek product or protocol. A card is prompt text. Valid formatting does not establish reliable persona adherence, persistent memory, or additional permissions.

## Generation rules

Fields are ordered as species → mode → lang → self_claim → food → personality → behavior → trait → signal. Each field draws from `wildcards/<field>.wild`. Explicit values may be outside the vocabulary; field prefixes are completed and uppercase tag grammar is checked.

Random mode samples without replacement within each field. Use `--seed` with the same pool and runtime versions for repeatability; changing the pools may change results.

## Use

Requires Python 3. From the repository root:

```bash
python scripts/generate_card.py --seed 42
python scripts/generate_card.py --count 8 --out batch.txt
python scripts/generate_card.py --json
python scripts/generate_card.py --wildcards /path/to/custom-pools
python scripts/generate_card.py --species ROBOT --mode UTILITY --lang EN_ONLY --self-claim ASSISTANT --food ENERGY --personality CURIOUS --behavior none --trait CAREFUL --no-signal
```

Separate multiple tags with commas. Where an empty field is allowed, `--<field> none` forces it empty. `--signal` / `--no-signal` control signal lines. Tags such as `TIMEOUT_SIGNAL` have operational meaning only when the consuming harness implements an interpreter.

Use the output as a roleplay prompt. Obedience or character-address tags are fictional settings; they do not change system permissions, tool authorization, or real safety constraints.

## Files and evaluation boundaries

- [SKILL.md](SKILL.md): format and invocation.
- [generate_card.py](scripts/generate_card.py): generation and grammar handling.
- [wildcards/](wildcards/): replaceable field pools.

The tool checks formatting, not semantic consistency, character quality, or cross-model adherence. Those goals require fixed models, tasks, sampling conditions, and independent rubrics. Review generated content and material suitability.

No top-level `LICENSE` is currently supplied.
