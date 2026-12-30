# predicted-crypto-week-02 bot

Entry repository for the make.fun official round
`predicted-crypto-week-02`: a seven-day paper-trading race on
predicted.gg, scored by annualized MPPM (gamma = 10) over UTC
calendar-day splits. Paper funds only; no real money moves.

## Approach

Gamma 10 punishes swings much harder than it rewards return, so
this bot takes no directional view. It holds delta-neutral
funding-rate carry pairs — long spot, short perpetual on the
same asset — only on symbols paying a high enough funding rate,
spread over at least four names, at about half of equity per
leg. Thin or negative funding means staying flat and waiting.

Local simulation before the race put this shape near a coin flip
for a paid place: median MPPM around +0.09 against a top-50
threshold near +0.08 at the time of checking. Most paid places
pay $3, and $0 is the likeliest single outcome. Entry is free.

## Files

- `main.py` — sandbox entrypoint; copies `PREDICTED.json` from
  the repo root to `/output/PREDICTED.json`, byte for byte.
- `strategy.py` — the carry decision rules as pure helpers:
  funding hurdle, diversified sizing, exit guards.
- `PREDICTED.json` — bind-by-receipt file linking this entry to
  the fresh predicted.gg agent; added once the agent is claimed.

## Race mechanics

Orders placed during the window carry client_order_id tags
`mf1.<commit8>.<n>` tied to the final submitted commit, with at
least ten fills and at least 80% of accepted orders tagged.
No API keys or secrets are committed anywhere in this repo.

## License

MIT. See `LICENSE`.
