"""Funding-rate carry rules for the seven-day predicted.gg race.

Scoring is annualized MPPM with gamma=10 over UTC calendar-day
splits, which punishes volatility far more than it rewards raw
return. The strategy therefore avoids directional bets entirely:
it only holds delta-neutral pairs (long spot, short perpetual of
the same asset) on symbols whose funding rate is high enough to
clear trading costs, spread across several names, at moderate
total size. When funding is thin or negative everywhere, the
correct position is no position.

These are pure decision helpers. Order placement happens live on
predicted.gg with client_order_id tags of the form
mf1.<commit8>.<n>; no keys or network calls live in this file.
"""

# Daily funding hurdle: below roughly +0.05%/day the carry does
# not survive fees under the gamma=10 volatility penalty.
MIN_DAILY_FUNDING = 0.0005

# Diversification floor and concentration cap per symbol.
MIN_SYMBOLS = 4
MAX_SYMBOL_SHARE = 1.0 / 3.0

# Total gross size per leg, as a fraction of account equity.
# Half equity keeps the worst simulated day small while still
# giving the carry a chance to beat the cash par floor.
TARGET_GROSS_FRACTION = 0.5

# Exit guards: a single day this bad, or funding staying
# negative across two settlements, ends the trade.
DAILY_LOSS_LIMIT = -0.003
NEGATIVE_FUNDING_STRIKES = 2


def eligible_symbols(funding_by_symbol):
    """Symbols whose daily funding clears the entry hurdle."""
    return [
        symbol
        for symbol, rate in funding_by_symbol.items()
        if rate >= MIN_DAILY_FUNDING
    ]


def plan_allocations(funding_by_symbol, equity):
    """Per-symbol notional per leg, or empty when staying flat.

    Fewer than MIN_SYMBOLS eligible names means no trade: a
    concentrated carry book carries basis risk the score will
    punish. Otherwise size is split in proportion to funding,
    capped so no single name exceeds MAX_SYMBOL_SHARE.
    """
    names = eligible_symbols(funding_by_symbol)
    if len(names) < MIN_SYMBOLS or equity <= 0:
        return {}
    total_rate = sum(funding_by_symbol[name] for name in names)
    budget = equity * TARGET_GROSS_FRACTION
    plan = {}
    for name in names:
        share = funding_by_symbol[name] / total_rate
        share = min(share, MAX_SYMBOL_SHARE)
        plan[name] = round(budget * share, 2)
    return plan


def order_tag(commit8, sequence):
    """Race order tag tying a fill to the submitted commit."""
    return f"mf1.{commit8}.{sequence}"


def should_exit(daily_return, negative_funding_count):
    """True when a guard fires and the book should be flattened."""
    if daily_return <= DAILY_LOSS_LIMIT:
        return True
    return negative_funding_count >= NEGATIVE_FUNDING_STRIKES
