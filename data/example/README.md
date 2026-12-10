# Example data (fictional)

"Fieldline" is a made-up company selling equipment tracking software to construction firms in Belgium and the Netherlands. Every company and person in these files is invented.

- `customers.csv`: 40 customers across two motions (high touch and low touch)
- `lost_deals.csv`: 10 lost deals
- `market.csv`: 120 companies, as the market-map step would produce them
- `connections.csv`: a LinkedIn export with 45 connections
- `tier-rules.example.json`: what the best-customers step could produce, so you can try `fit-tiers` straight away

Quick test without Claude:

```sh
python3 scripts/load.py data/example
python3 scripts/tier.py data/example data/example/tier-rules.example.json
python3 scripts/warm_paths.py data/example
```
