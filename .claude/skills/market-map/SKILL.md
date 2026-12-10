---
name: market-map
description: Build a full map of a B2B market (every company that could buy) from open data and the user's CRM, deduped into one table. Use when the user asks to map a market, size a TAM, or find all companies in a segment or country.
---

# Market map

Get every company in the market into one table, so you can tier the whole market instead of the accounts someone happened to add to the CRM.

## Before you start

Ask, in one message:

1. Which country or countries?
2. Which industries? If `out/tier-rules.json` exists, propose the industries and size range from it.
3. Do they have a CRM export of current accounts? (So we can mark existing customers and open deals.)
4. Any budget for paid data? Default is free open data only.

## Sources

Start free. Only suggest paid sources if the free ones can't answer the question.

| Country | Free source | What you get |
|---|---|---|
| Belgium | KBO / BCE Open Data (kbopub.economie.fgov.be, free account, monthly zip) | Every company, NACE codes, address, legal form, status |
| Belgium | NBB annual accounts (consult.cbso.nbb.be) | Employees (FTE), turnover for larger companies |
| Netherlands | KvK open data (limited) | SBI codes, region |
| France | SIRENE (api.insee.fr, free) | NAF codes, headcount band |
| UK | Companies House API (free key) | SIC codes, status, officers |
| Germany | Handelsregister (manual) or paid sources | Register data |

Paid options when needed: Ocean.io, Apollo, Clay, Sales Navigator exports. Always say the cost and wait for a yes.

## Steps

1. Translate the industries into industry codes (NACE, NAF, SIC, SBI). Show the codes and ask the user to confirm before filtering.
2. Download or read the source files. Filter on codes, active status and country.
3. Add size where possible (employees, revenue). Leave blank when unknown.
4. Dedupe on company number first, then on normalized name plus city.
5. Match the CRM export if given: set `crm_status` to customer, open deal, lost, or blank.
6. Write `data/<folder>/market.csv` with the columns from `data/templates/market.csv` and load it: `python3 scripts/load.py data/<folder>`.

## Report

- Total companies, split by industry and size band.
- How many were already in the CRM, and what share of the market that is.
- What's missing (for example, no headcount for 40% of rows) and the cheapest way to fill it.

Never claim a number you didn't count.
