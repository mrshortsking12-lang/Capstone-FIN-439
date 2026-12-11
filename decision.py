"""Historical GOLF valuation, allocation screen, and reproducible output."""
import argparse
import json
import math

from integrated_golf import CASES, assumptions, value, wacc
from portfolio import reserve_eligible_weight

PRICE = 79.82
PRICE_DATE = "2025-12-31"
EVIDENCE_DATE = "2026-08-06"
MARGIN_OF_SAFETY = 0.20
MAX_DOWNSIDE_LOSS = 0.01
POSITION_CAP = 0.05
MIN_RESERVE = 0.03
# Gross-margin stress band from the Project 1 operating workbench.
BASE_MARGIN_BOUNDS = (0.44, 0.50)
# Comparison tolerance carried forward from the Project 2 mandate evaluator.
EPSILON = 1e-10


def mandate_checks(weight, reserve, downside_loss):
    """Adapt the Project 2 per-rule portfolio verdict to the GOLF/cash mandate."""
    weights = (weight, reserve)
    return {
        "Long-only and fully invested": min(weights) >= -EPSILON and abs(sum(weights) - 1) <= EPSILON,
        "GOLF within issuer cap": weight <= POSITION_CAP + EPSILON,
        "Cash reserve minimum met": reserve + EPSILON >= MIN_RESERVE,
        "Portfolio stress-loss budget met": weight * downside_loss <= MAX_DOWNSIDE_LOSS + EPSILON,
    }


def evaluate(rate=None, price=PRICE, price_date=PRICE_DATE, base_margin=None):
    rate = wacc() if rate is None else rate
    if price_date != PRICE_DATE:
        raise ValueError(f"Price date must match the {PRICE_DATE} valuation anchor.")
    if not math.isfinite(price) or price < 0.01:
        raise ValueError("Enter a finite price of at least $0.01 per share.")
    if not math.isfinite(rate) or not 0.04 <= rate <= 0.15:
        raise ValueError("Enter a WACC between 4% and 15%.")
    drivers = dict(CASES)
    if base_margin is not None:
        if not BASE_MARGIN_BOUNDS[0] <= base_margin <= BASE_MARGIN_BOUNDS[1]:
            raise ValueError("Enter a base gross margin between 44% and 50%.")
        drivers["base"] = {**CASES["base"], "margin": base_margin}
    valuations = {case: value(assumptions(case, overrides), rate=rate)
                  for case, overrides in drivers.items()}
    base = valuations["base"]["per_share"]
    downside = valuations["downside"]["per_share"]
    entry_ceiling = base * (1 - MARGIN_OF_SAFETY)
    downside_loss = max(0.0, 1 - downside / price)
    risk_cap = MAX_DOWNSIDE_LOSS / downside_loss if downside_loss else POSITION_CAP
    # Classroom sleeve starts in cash. Size is capped by issuer, stress loss, and reserve rules.
    candidate = min(POSITION_CAP, risk_cap, 1 - MIN_RESERVE)
    candidate_passes = all(mandate_checks(candidate, 1 - candidate, downside_loss).values())
    weight = candidate if price <= entry_ceiling and candidate_passes else 0.0
    reserve = reserve_eligible_weight(
        [1 - weight, weight], [{"reserve_eligible": True}, {"reserve_eligible": False}]
    )
    return {
        "price_date": price_date, "evidence_cutoff": EVIDENCE_DATE,
        "price_usd_per_share": price, "wacc": rate,
        "terminal_growth": valuations["base"]["terminal_growth"],
        "terminal_roic": valuations["base"]["terminal_roic"],
        "drivers_by_scenario": drivers,
        "value_usd_per_share": {case: result["per_share"] for case, result in valuations.items()},
        "base_terminal_value_share_of_ev": valuations["base"]["terminal_share"],
        "entry_ceiling_usd_per_share": entry_ceiling,
        "downside_loss_fraction": downside_loss,
        "risk_capped_candidate_weight": candidate,
        "screened_weight": weight, "reserve_weight": reserve,
        "portfolio_stress_loss_fraction": weight * downside_loss,
        "policy": {"margin_of_safety": MARGIN_OF_SAFETY, "issuer_cap": POSITION_CAP,
                   "max_portfolio_stress_loss": MAX_DOWNSIDE_LOSS, "min_reserve": MIN_RESERVE},
        "screen_action": "Review a pilot allocation" if weight else "Watch / defer GOLF",
        "system_status": "Revise before decision use",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--wacc", type=float, help="WACC as a fraction")
    args = parser.parse_args()
    print(json.dumps(evaluate(rate=args.wacc), indent=2, allow_nan=False))
