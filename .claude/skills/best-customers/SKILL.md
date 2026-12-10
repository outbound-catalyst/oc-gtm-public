---
name: best-customers
description: Define a company's best customers from its own results (impact, retention, expansion) and turn the pattern into tier rules. Use when the user asks who their best customers are, what their ICP is, or wants tier rules for finding more of them.
---

# Best customers

Define the best customers from what actually happened, then describe what they share so the team can find more of them.

## Inputs

- `customers.csv`: one row per customer account. See `data/templates/customers.csv` for the columns.
- `lost_deals.csv`: lost deals and churn reasons. Optional, but the contrast makes the pattern much sharper.

Ask which folder to use (`data/example/` or `data/mine/`) if the user didn't say. Read both files fully before starting.

Required columns: `account_id, gtm_motion, commit_month, acv_committed, arr_after_onboarding, arr_current, expansion_arr, churned, months_to_first_impact, impact_achieved`.
Explaining columns: `industry, employee_count, country, tech_stack, pain, impact_promised, trigger_event, champion_role, economic_buyer_role, loss_or_churn_reason`.

If required columns are mostly empty, stop after step 1 and say which fields to collect.

## Rules

- Use only the rows provided. Do not invent customers, quotes, industries or causes.
- A blank field is missing. Say so.
- Judge each `gtm_motion` separately. Never blend product-led and enterprise accounts into one profile.
- If a motion has fewer than 20 Best accounts, call its pattern a hypothesis.
- A customer who merely didn't churn is not Best. A large logo with weak retention is not Best. A fast close that churned in onboarding is a bad-fit win.

## Step 1. Score the rows

Inside each motion, mark every account:

- **Best**: impact achieved, still a customer, expansion revenue above zero.
- **Retained**: still a customer, impact partial or yes, no expansion.
- **Bad fit**: churned, onboarding churn (arr_after_onboarding well below acv_committed), or impact never achieved.
- **Unknown**: outcome fields too incomplete to judge.

Show the counts per motion and list the account IDs in each group.

## Step 2. What do Best have that Bad fit don't?

Compare only fields filled in for both groups, in this order:

1. Situation: industry, size, country, stack, security, maturity
2. Pain: the problem they had
3. Impact: what was promised, whether it happened, how long it took
4. Critical event: the deadline or trigger
5. Decision: champion role, economic buyer role, who uses the product

Ignore traits that are as common in Bad fit as in Best. Use the lost deals as extra contrast.

Then check the economics where data allows: ACV, months to first impact (speed), expansion (value over time). Mention it if the Best group is also the slowest or most expensive to win.

## Step 3. Write the definition

For each motion with Best accounts:

- One sentence: the best customer, tied to the evidence.
- The few fields that separate Best from Bad fit, with the real values or ranges.
- The anti-pattern: who looks similar and still fails, and which field gives them away.
- Tier rules a person can apply to a new list without rereading the chat:
  - **Tier 1**: matches the Best pattern on situation and on pain, impact or trigger.
  - **Tier 2**: matches situation, but pain, impact or trigger is unproven.
  - **Tier 3**: only industry and size match.
- What to find out before spending money on Tier 2.
- Which closed loop the rows support: referrals, champions who change jobs, or expansion inside the account. If none, say so.

## Step 4. List the holes

List the fields that would change the tiers if they were filled in.

## Output

Write `out/best-customers.md` with steps 1 to 4, and `out/tier-rules.json` in this shape so `fit-tiers` can apply it:

```json
{
  "motion": "high touch",
  "confidence": "hypothesis",
  "situation": [
    {"field": "industry", "in": ["General contractor", "Infra"]},
    {"field": "employee_count", "min": 100, "max": 500},
    {"field": "country", "in": ["BE", "NL"]}
  ],
  "evidence": [
    {"field": "signals", "contains_any": ["multi-site", "hiring fleet manager"]}
  ],
  "tier3": [
    {"field": "industry", "in": ["General contractor", "Infra"]},
    {"field": "employee_count", "min": 50, "max": 1000}
  ]
}
```

Only use fields that exist in `market.csv`. Do not stop to write a target list, a weighted score or an email. Stop at the definition and the rules.
