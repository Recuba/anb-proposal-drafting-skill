#!/usr/bin/env python3
"""
test_validate.py -- Unit tests for validate_output.py

Six test cases verifying the ANB proposal text validator.
"""

import unittest

from validate_output import validate


class TestValidateOutput(unittest.TestCase):
    """Tests for the validate_output validator."""

    # ---- Minimal well-formed Tier 2 text used as a baseline ----
    CLEAN_TIER2 = (
        "Sales decreased to record SR 22MM in 2022 compared to SR 25MM in 2021 "
        "due to overall market condition and competition. "
        "COGS margin improved to read 60% vs 65% in 2021 mainly due to lower shipping cost. "
        "Operating expenses remained within 2021 level of SR 12MM. "
        "Interest expense increased to record SR 262M vs SR 104M due to higher interest rates. "
        "As a result, client has recorded net loss margin of (13%) i.e. (SR 2.9MM) "
        "compared to net loss margin of (10%) i.e. (SR 2.4MM) in 2021. "
        "Cash balance increased to be SR 1.2MM compared to SR 848M in 2021. "
        "Net inventory slightly decreased by 1.4% to stand at SR 37MM compared to SR 38MM. "
        "Account payable trade increased to reach SR 6MM compared to SR 5M in 2021. "
        "TNW decreased by 24% reaching SR 9MM in 2022 compared to SR 12MM due to the "
        "achieved net loss, as a result, leverage increased to stand at 4.46 vs 3.21 in 2021. "
        "However, 83% of the liabilities are from related parties to support business. "
        # Pad to reach word count above 300 for tier 2
        "The client maintains adequate liquidity and working capital ratios. "
        "Current ratio stands at 1.05 compared to 1.10 in the prior year. "
        "Debt service coverage remains within acceptable levels at 1.3x. "
        "The overall financial position remains stable with support from related parties. "
        "Management continues to implement cost optimization measures. "
        "The company expects improved performance in the coming period. "
        "Inventory turnover remains healthy given the nature of the products. "
        "Receivables are collected within standard industry terms. "
        "Fixed assets include equipment and warehouse facilities. "
        "The company has maintained its market position despite the downturn."
    )

    def test_catches_sar(self):
        """'SAR 45MM' should be flagged as an error."""
        text = "Revenue reached SAR 45MM in 2022."
        result = validate(text, tier=2)
        error_codes = [e.code for e in result.errors]
        self.assertIn("SAR_USAGE", error_codes)
        self.assertFalse(result.passed)

    def test_catches_million(self):
        """'SR 45 million' should be flagged as an error."""
        text = "Revenue reached SR 45 million in 2022."
        result = validate(text, tier=2)
        error_codes = [e.code for e in result.errors]
        self.assertIn("SPELLED_OUT_NUMBER", error_codes)
        self.assertFalse(result.passed)

    def test_catches_grew(self):
        """'Revenue grew' should be flagged as a banned verb error."""
        text = "Revenue grew to SR 50MM in 2022."
        result = validate(text, tier=2)
        error_codes = [e.code for e in result.errors]
        self.assertIn("BANNED_VERB", error_codes)
        self.assertFalse(result.passed)

    def test_clean_tier2_passes(self):
        """A well-formed Tier 2 financial analysis text should pass validation."""
        result = validate(self.CLEAN_TIER2, tier=2)
        self.assertTrue(
            result.passed,
            f"Expected PASS but got errors: "
            f"{[(e.code, e.message, e.found) for e in result.errors]}",
        )

    def test_catches_minus_sign_loss(self):
        """'-SR 2.1MM' should be flagged -- must use parentheses."""
        text = "The client reported a net loss of -SR 2.1MM in 2022."
        result = validate(text, tier=2)
        error_codes = [e.code for e in result.errors]
        self.assertIn("MINUS_SIGN_LOSS", error_codes)
        self.assertFalse(result.passed)

    def test_catches_rationale_metric_walkthrough(self):
        """Sequential metrics in Tier 3 should trigger a walkthrough warning."""
        text = (
            "Revenue increased by 10% to reach SR 50MM. "
            "COGS margin improved to 45% in 2022. "
            "Operating expense increased to SR 15MM. "
            "Interest expense increased to SR 1.5MM. "
            "Net income for 2022 recorded SR 8MM (NPM: 16%). "
            "Based on the above, we note the client has adequate financial position."
        )
        result = validate(text, tier=3)
        warning_codes = [w.code for w in result.warnings]
        self.assertIn("METRIC_WALKTHROUGH", warning_codes)


if __name__ == "__main__":
    unittest.main()
