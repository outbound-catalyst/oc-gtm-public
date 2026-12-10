---
name: crm-import
description: Pull customers, closed-won and closed-lost deals from the user's CRM (HubSpot first) into customers.csv and lost_deals.csv, so the best-customers model can run. Use when the user wants to use their CRM data, connect HubSpot, or skip filling in the CSV templates by hand.
---

# CRM import

Fill `data/mine/customers.csv` and `data/mine/lost_deals.csv` from the CRM, then show exactly which fields are still missing.

## 1. Check the connection

Look for HubSpot tools in this session (run `/mcp` or check the tool list).

- **Connected:** go to step 2.
- **Not connected:** give the user two options and wait:
  1. Connect HubSpot's MCP server to Claude Code, following HubSpot's developer docs. Read-only access is enough.
  2. No connection needed: export from HubSpot (Companies and Deals, all properties, CSV) and drop the files in `data/mine/hubspot/`. Then continue at step 3 with those files.

Never ask for API keys or passwords in the chat.

## 2. Pull the data (read only)

Never create, update or delete anything in the CRM.

1. Look up the deal and company properties first, so you use the real property names in this portal. Note custom properties that look like churn, renewal, health, impact, onboarding or loss reason.
2. Pull all deals in won or lost stages, with: name, amount, close date, stage, pipeline, deal type (new or existing business), loss reason, associated company.
3. Pull the associated companies with: name, domain, industry, employee count, country, lifecycle stage, and any churn or renewal properties found in step 1.
4. If there are more than 1,000 deals, say how many and ask before pulling them all.

## 3. Map to the templates

| Template column | From HubSpot | Rule |
|---|---|---|
| account_id | company ID | |
| account_name | company name | Stays in `data/mine/` only |
| gtm_motion | pipeline, or deal size band | Ask the user how their motions map. Don't guess. |
| commit_month | close date of the first won deal | YYYY-MM |
| acv_committed | amount of the first won deal | |
| expansion_arr | sum of later won deals of type existing business | Only if deal type is used. Otherwise blank. |
| arr_current | a current ARR or MRR property, if one exists | Otherwise blank |
| churned | a churn property, or lifecycle stage "former customer" | Otherwise blank |
| industry, employee_count, country | company properties | |
| loss_or_churn_reason | closed lost reason, churn reason property | |

Lost deals (closed lost, no won deal on the company) go to `lost_deals.csv`.

## 4. Read the notes, carefully

Pain, trigger event, champion role and impact usually live in notes, emails and call logs, not in fields.

- Only for won customers, read the notes and logged calls on the deal and company.
- Fill `pain`, `trigger_event`, `champion_role`, `impact_promised` only where the text says it. Quote a few words as evidence in a separate `notes_evidence` column.
- If the notes don't say it, leave the cell blank. Never infer.
- Ask before reading notes on more than 100 accounts.

## 5. Report

- How many customers and lost deals were written.
- Per column: how many cells are filled, from fields or from notes.
- The fields still mostly blank, and who in the team could fill them (CS for impact and churn, sales for pain and trigger).
- Then offer to run `best-customers`. If impact, retention or expansion are mostly blank, say the result will be a size-and-industry sketch.

Everything stays in `data/mine/`, which git ignores.
