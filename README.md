# AI GTM starter kit

Find more of your best customers with Claude Code, a few CSV files and a local database.

Built for the **Reinventing Go-to-Market with AI** deep dive in Brussels (11 Dec 2026) by [Outbound Catalyst](https://outboundcatalyst.com). Pull it during the session or after, run it on your own data.

## What it does

Six steps, each one a Claude Code skill you can call in plain language:

| Step | Skill | You ask | You get |
|---|---|---|---|
| 0 | `crm-import` | "Pull our customers from HubSpot" | customers.csv and lost_deals.csv filled from the CRM, plus the fields still missing |
| 1 | `best-customers` | "Who are our best customers?" | Best, Retained, Bad fit per motion, the traits that separate them, tier rules |
| 2 | `market-map` | "Map the market for these tier rules" | Every company in your market in one table, from open data |
| 3 | `fit-tiers` | "Tier the market" | Tier 1, 2, 3 per account, with the reason |
| 4 | `warm-paths` | "Who do we already know in Tier 1?" | Tier 1 accounts where you have a 1st-degree connection |
| 5 | `messaging-matrix` | "Write the messaging matrix" | One row per segment and persona: the job, the angle, the proof |

Nothing gets sent anywhere. The kit builds the list, the rules and the messaging. Sending stays with you.

## Setup (10 minutes)

1. Install [Claude Code](https://docs.claude.com/en/docs/claude-code/overview) and Python 3.10+.
2. Clone this repo and open it:
   ```sh
   git clone https://github.com/outbound-catalyst/oc-gtm-public
   cd oc-gtm-public
   claude
   ```
3. Try it on the example data first (a made-up company, no real customers):
   > "Run the best-customers skill on data/example"
4. Then use your own data. Either connect your CRM and ask:
   > "Pull our customers from HubSpot"

   or copy the templates and fill them in:
   ```sh
   mkdir -p data/mine
   cp data/templates/*.csv data/mine/
   ```

`data/mine/` is in `.gitignore`, so your customer data never ends up in a commit.

### Database

The default is a local SQLite file (`gtm.db`), no setup needed:

```sh
python3 scripts/load.py data/example   # or data/mine
```

Want Postgres instead (Neon, Supabase, your own)? Put `DATABASE_URL=postgres://...` in a `.env` file and tell Claude to use it. The schema in `scripts/schema.sql` works on both.

## The data you need

| File | What goes in | Needed for |
|---|---|---|
| `customers.csv` | One row per customer: revenue, churn, expansion, impact, pain, trigger, roles | Step 1 |
| `lost_deals.csv` | Deals you lost that looked similar, and why | Step 1 (the contrast) |
| `market.csv` | Filled by step 2, or paste your own account list | Steps 3 to 5 |
| `connections.csv` | Your LinkedIn export (Settings, Data privacy, Get a copy of your data, Connections) | Step 4 |

Leave cells blank when you don't know. Don't fill them with averages or what you hope is true. A blank tells the agent what to collect next.

## How to read the result

- A **best customer** got the promised impact, stayed, and expanded. Not the biggest logo, not the fastest close.
- Judge each go-to-market motion on its own. Product-led and enterprise accounts are not one pattern.
- Fewer than 20 best customers in a motion? The pattern is a **hypothesis**. Use it, then test it with campaigns.
- Then check the economics: high margin, low effort to serve, fast to close.

## Where it goes wrong

- **No process yet.** You can't automate what nobody does the same way twice. Write the playbook first.
- **No clear objective.** An agent without a goal makes noise. Pick the stage of the funnel that leaks most.
- **Fresh domains, cold blast.** If you take this list to email: warm up new domains for 3 to 4 weeks and test inbox placement first.

## Files

```
CLAUDE.md                  rules the agent follows in this repo
.claude/skills/            the six skills
data/templates/            empty CSVs with the right columns
data/example/              a fictional company to practise on
scripts/                   load data, tier the market, find warm paths
docs/blueprint.md          the one-page worksheet from the session
```

## License

MIT. Use it, change it, share it. If it helps, tell us what you built: olivier@outboundcatalyst.com
