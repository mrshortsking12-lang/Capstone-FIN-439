"""Run with python3 -m unittest -v test_validation."""
import json
from pathlib import Path
import unittest

from decision import evaluate
from integrated_golf import discount_cash_flows


class CapstoneValidation(unittest.TestCase):
    def test_published_week_three_discounting(self):
        cash_flows = []
        previous = 100
        for growth in (0.08, 0.06, 0.05, 0.04, 0.03):
            previous *= 1 + growth
            cash_flows.append(previous)

        for rate, expected_per_share in ((0.10, 27.50), (0.11, 23.41)):
            with self.subTest(wacc=rate):
                explicit, terminal = discount_cash_flows(
                    cash_flows, cash_flows[-1] * 1.03, rate, 0.03
                )
                enterprise_value = explicit + terminal
                per_share = (enterprise_value + 50 - 300) / 50
                self.assertEqual(round(per_share, 2), expected_per_share)
                if rate == 0.10:
                    self.assertAlmostEqual(terminal / enterprise_value, 0.724, places=3)

    def test_frozen_baseline_and_changed_case(self):
        root = Path(__file__).resolve().parent
        for rate, filename in ((None, "visible-output.json"),
                               (0.05, "docs/changed-input-output.json")):
            with self.subTest(wacc=rate):
                self.assertEqual(evaluate(rate=rate), json.loads((root / filename).read_text()))

    def test_mismatched_reference_date_blocks_allocation(self):
        with self.assertRaisesRegex(ValueError, "Price date must match"):
            evaluate(price_date="2026-08-06")

    def test_valuation_gate_then_downside_limit(self):
        at_ceiling = evaluate(price=evaluate()["entry_ceiling_usd_per_share"])
        above_ceiling = evaluate(price=at_ceiling["price_usd_per_share"] + 0.01)
        self.assertGreater(at_ceiling["screened_weight"], 0)
        self.assertAlmostEqual(at_ceiling["portfolio_stress_loss_fraction"], 0.01)
        self.assertEqual(above_ceiling["screened_weight"], 0)


if __name__ == "__main__":
    unittest.main()
