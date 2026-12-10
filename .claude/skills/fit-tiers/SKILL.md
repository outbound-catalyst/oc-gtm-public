---
name: fit-tiers
description: Apply tier rules to every company in the market map and explain each tier. Use when the user asks to tier, score, qualify or prioritise the market or an account list.
---

# Fit tiers

Apply the rules from `best-customers` to the whole market, so every account gets Tier 1, 2, 3 or Out, with the reason.

## Inputs

- `out/tier-rules.json` (from the `best-customers` skill). If it's missing, run `best-customers` first or ask the user to state the rules.
- `market.csv` in the chosen data folder.

## Run

```sh
python3 scripts/tier.py data/<folder> out/tier-rules.json
```

This writes `out/tiers.csv` with `tier` and `reason` per account, and prints the counts.

## Then

1. Show the counts per tier, and per industry inside Tier 1.
2. Show 5 Tier 1 accounts with their reasons, so the user can sanity-check them.
3. Ask: "Do any of these look wrong?" If the user disagrees with an account, change the rule, not the account. Re-run.
4. If a rule is too strict (Tier 1 under 20 accounts) or too loose (Tier 1 over a third of the market), say so and suggest which rule to change.

Changing a rule and re-running should take seconds. That's the point: the room can argue about the rules, and the list follows.
