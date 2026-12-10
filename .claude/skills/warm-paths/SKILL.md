---
name: warm-paths
description: Find Tier 1 and Tier 2 accounts where the team already has a 1st-degree LinkedIn connection, and suggest the warm play per account. Use when the user asks who they already know at target accounts, for warm intros, or for 1st-degree plays.
---

# Warm paths

Start warm. Before any cold outreach, find the target accounts where someone on the team already knows someone.

## Inputs

- `out/tiers.csv` (from `fit-tiers`).
- One or more LinkedIn connection exports in the data folder, named `connections.csv` or `connections_<name>.csv`. How to get one: LinkedIn, Settings, Data privacy, Get a copy of your data, Connections. It arrives by email within about 10 minutes.

## Run

```sh
python3 scripts/warm_paths.py data/<folder>
```

This matches connections to accounts on normalized company name and writes `out/warm-paths.csv`.

## Then

1. Show how many Tier 1 and Tier 2 accounts have at least one connection, and through whom.
2. Name matching is fuzzy. List matches marked `check` and ask the user to confirm them.
3. Per account, suggest one play:
   - **1st degree, decision maker**: a direct, personal message from the person who knows them.
   - **1st degree, not the buyer**: ask for a warm intro to the right person, and name that role.
   - **No connection**: leave it for signal-based outreach.
4. Draft messages only if asked. Never send anything.
