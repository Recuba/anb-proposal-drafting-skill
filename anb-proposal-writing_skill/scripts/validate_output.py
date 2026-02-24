#!/usr/bin/env python3
"""
validate_output.py -- Deterministic regex-based validator for ANB proposal text.

Checks generated text against formatting rules and corpus patterns.
Exit code 0 = pass, 1 = fail.

Two section types:
  - Tier 2: Detailed Financial Analysis (Appendix 2)
  - Tier 3: Justification / Rationale

CLI usage:
    python validate_output.py --tier 2 --file output.txt
    python validate_output.py --tier 3 --file output.txt
    echo "text" | python validate_output.py --tier 2
"""

import argparse
import re
import sys
from dataclasses import dataclass, field
from typing import List, Optional


# ---------------------------------------------------------------------------
# Data classes
# ---------------------------------------------------------------------------

@dataclass
class Issue:
    level: str          # "ERROR" or "WARNING"
    code: str           # machine-readable code, e.g. "SAR_USAGE"
    message: str        # human-readable description
    found: Optional[str] = None
    fix: Optional[str] = None


@dataclass
class ValidationResult:
    tier: int
    word_count: int
    errors: List[Issue] = field(default_factory=list)
    warnings: List[Issue] = field(default_factory=list)

    @property
    def passed(self) -> bool:
        return len(self.errors) == 0


# ---------------------------------------------------------------------------
# Rule definitions
# ---------------------------------------------------------------------------

def _check_sar_usage(text: str) -> Optional[Issue]:
    """No 'SAR' -- must be 'SR'."""
    m = re.search(r'\bSAR\b', text)
    if m:
        return Issue(
            level="ERROR",
            code="SAR_USAGE",
            message='Uses "SAR" instead of "SR"',
            found=m.group(),
            fix='Replace "SAR" with "SR". SAR only appears in Account Profitability headers.',
        )
    return None


def _check_spelled_out_numbers(text: str) -> Optional[Issue]:
    """No 'million' or 'thousand' spelled out -- must use MM/M."""
    m = re.search(r'\b(million|thousand)\b', text, re.IGNORECASE)
    if m:
        return Issue(
            level="ERROR",
            code="SPELLED_OUT_NUMBER",
            message='Uses spelled-out number word instead of MM/M suffix',
            found=m.group(),
            fix='Replace "million" with "MM" and "thousand" with "M".',
        )
    return None


def _check_banned_verbs(text: str) -> Optional[Issue]:
    """No banned verbs: grew, rose, stood at, amounted to, totaled."""
    patterns = [
        (r'\bgrew\b', "grew"),
        (r'\brose\b', "rose"),
        (r'\bstood\s+at\b', "stood at"),
        (r'\bamounted\s+to\b', "amounted to"),
        (r'\btotaled\b', "totaled"),
    ]
    for pat, verb in patterns:
        m = re.search(pat, text, re.IGNORECASE)
        if m:
            return Issue(
                level="ERROR",
                code="BANNED_VERB",
                message=f'Uses banned verb "{verb}"',
                found=m.group(),
                fix=f'Replace "{verb}" with an approved ANB verb (e.g. "increased", "decreased", "to reach", "to record").',
            )
    return None


def _check_because(text: str) -> Optional[Issue]:
    """No 'because' -- must use 'mainly due to' or 'due to'."""
    m = re.search(r'\bbecause\b', text, re.IGNORECASE)
    if m:
        return Issue(
            level="ERROR",
            code="BECAUSE_USAGE",
            message='Uses "because" instead of "mainly due to" / "due to"',
            found=m.group(),
            fix='Replace "because" with "mainly due to" or "due to".',
        )
    return None


def _check_attributable(text: str) -> Optional[Issue]:
    """No 'is attributable to'."""
    m = re.search(r'\bis\s+attributable\s+to\b', text, re.IGNORECASE)
    if m:
        return Issue(
            level="ERROR",
            code="ATTRIBUTABLE_USAGE",
            message='Uses "is attributable to"',
            found=m.group(),
            fix='Replace with "mainly due to" or "due to".',
        )
    return None


def _check_minus_sign_loss(text: str) -> Optional[Issue]:
    """No minus sign for losses -- must use parentheses, e.g. (SR 2.1MM)."""
    m = re.search(r'-\s*SR\s*[\d.,]+\s*(?:MM|M|Bln)', text)
    if m:
        return Issue(
            level="ERROR",
            code="MINUS_SIGN_LOSS",
            message='Uses minus sign for loss instead of parentheses',
            found=m.group(),
            fix='Replace "-SR X" with "(SR X)" to denote losses per ANB convention.',
        )
    return None


def _check_loss_of_sr(text: str) -> Optional[Issue]:
    """No 'a loss of SR' -- should use parentheses notation."""
    m = re.search(r'\ba\s+loss\s+of\s+SR\b', text, re.IGNORECASE)
    if m:
        return Issue(
            level="ERROR",
            code="LOSS_OF_SR",
            message='Uses "a loss of SR" instead of parenthetical notation',
            found=m.group(),
            fix='Use parentheses for losses, e.g. "(SR 2.1MM)" instead of "a loss of SR 2.1MM".',
        )
    return None


def _check_raw_numbers(text: str) -> Optional[Issue]:
    """No raw numbers without MM/M/Bln suffix (after SR)."""
    # Match "SR" followed by a number that does NOT end with MM, M, Bln, or %
    # Allow things like "SR 1.2MM" but flag "SR 1,200,000" or "SR 45"
    # We look for SR + number >= 1000 with no suffix, or SR + decimal without suffix
    m = re.search(
        r'\bSR\s*[\d,]+(?:\.\d+)?\s*(?!MM\b|M\b|Bln\b|%)',
        text,
    )
    if m:
        # Only flag if the matched number is large enough to need a suffix
        # Extract the numeric part
        num_match = re.search(r'[\d,]+(?:\.\d+)?', m.group())
        if num_match:
            raw = num_match.group().replace(',', '')
            try:
                val = float(raw)
                if val >= 1000:
                    return Issue(
                        level="WARNING",
                        code="RAW_NUMBER",
                        message='Possible raw number without MM/M/Bln suffix',
                        found=m.group().strip(),
                        fix='Use SR with MM/M/Bln suffix (e.g. SR 1.2MM, SR 500M).',
                    )
            except ValueError:
                pass
    return None


def _check_shareholders_equity(text: str) -> Optional[Issue]:
    """No 'shareholders' equity' -- must be 'owners' equity' or TNW."""
    m = re.search(r"shareholders['.\u2019]?\s*equity", text, re.IGNORECASE)
    if m:
        return Issue(
            level="ERROR",
            code="SHAREHOLDERS_EQUITY",
            message='Uses "shareholders\' equity" instead of "owners\' equity" or "TNW"',
            found=m.group(),
            fix='Replace with "owners\' equity" or "TNW".',
        )
    return None


def _check_tangible_net_worth(text: str) -> Optional[Issue]:
    """No 'Tangible Net Worth' spelled out -- use TNW."""
    m = re.search(r'\bTangible\s+Net\s+Worth\b', text)
    if m:
        return Issue(
            level="ERROR",
            code="TANGIBLE_NET_WORTH",
            message='Spells out "Tangible Net Worth" instead of using "TNW"',
            found=m.group(),
            fix='Replace "Tangible Net Worth" with "TNW".',
        )
    return None


def _check_non_anb_vocabulary(text: str) -> List[Issue]:
    """Detect MBA/consulting vocabulary that does NOT exist in the ANB corpus.

    Models tend to 'upgrade' language with professional-sounding phrases that
    no ANB analyst has ever written. These are flagged as errors.
    """
    banned_phrases = [
        # MBA/consulting language -> ANB replacement
        (r'\bdurable\s+competitive\s+advantage\b',
         "durable competitive advantage",
         'Use "good market share in their field" or "one of the major players in [industry]".'),
        (r'\bcontractual\s+revenue\s+visibility\b',
         "contractual revenue visibility",
         'Use "long-term contracts with [clients]" or "stable and recurring revenues".'),
        (r'\boperational\s+resilience\b',
         "operational resilience",
         'Use "acceptable financial performance" or "good financial position".'),
        (r'\brobust\s+(?:guarantor|security|collateral)\s+coverage\b',
         "robust [guarantor/security] coverage",
         'Use "J&S Personal guarantee from [Name] with estimated NW of SR [X]MM".'),
        (r'\bassured\s+collection\s+visibility\b',
         "assured collection visibility",
         'Use "stable and recurring revenues" or "long-term contracts with [clients]".'),
        (r'\bdeep\s+execution\s+capabilit(?:y|ies)\b',
         "deep execution capability",
         'Use "the required experience and technical skills" or "experienced management".'),
        (r'\bstrategic\s+positioning\b',
         "strategic positioning",
         'Use "good market share" or "one of the major players in [industry]".'),
        (r'\bcomprehensive\s+security\s+package\b',
         "comprehensive security package",
         'Use "tangible security" or "title deeds valued SR [X]MM".'),
        (r'\bnormalize(?:d|s)?\s+(?:to|at)\b',
         "normalized to/at",
         'Use "if reclassified as equity, leverage would notably improve to [X]x".'),
        (r'\bsustainable\s+growth\s+trajectory\b',
         "sustainable growth trajectory",
         'Use "sales increased to reach SR [X]MM" — state the fact, not the editorial.'),
        (r'\bsound\s+financial\s+fundamentals\b',
         "sound financial fundamentals",
         'Use "acceptable financial position" or "acceptable financial performance".'),
        (r'\bdiversified\s+revenue\s+streams?\b',
         "diversified revenue streams",
         'Use "multiple business divisions" or list the actual divisions.'),
        (r'\bproven\s+track\s+record\b',
         "proven track record",
         'Use "satisfactory relationship since inception in [year]" or "long, trouble-free relationship".'),
        (r'\brobust\s+pipeline\b',
         "robust pipeline",
         'Use "on hand backlog is SR [X]MM from [N] projects".'),
        (r'\bstrong\s+cash\s+generation\b',
         "strong cash generation",
         'Use "EBITDA of SR [X]MM" — state the number, not the editorial.'),
        (r'\bwell[- ]positioned\s+to\b',
         "well-positioned to",
         'Do not use. Describe the specific advantage directly.'),
        (r'\bdemonstrated\s+abilit(?:y|ies)\b',
         "demonstrated ability",
         'Use "management skills and experience in the industry".'),
        (r'\bensuring\s+continuity\b',
         "ensuring continuity",
         'State the management fact directly without editorializing.'),
        (r'\bpricing\s+protection\b',
         "pricing protection",
         'Not ANB vocabulary. Remove or describe the specific commercial advantage.'),
        (r'\bcompetitive\s+(?:edge|moat)\b',
         "competitive edge/moat",
         'Use "good market share" or describe the specific agency/distributorship.'),
        (r'\bholistic\s+(?:approach|view|assessment)\b',
         "holistic approach/view",
         'Not ANB vocabulary. Be specific about what is being assessed.'),
        (r'\bsynerg(?:y|ies|istic)\b',
         "synergy/synergistic",
         'Not ANB vocabulary. Describe the specific benefit.'),
        (r'\bscalable\s+(?:business|model|platform)\b',
         "scalable business/model",
         'Not ANB vocabulary. State the revenue or backlog figures instead.'),
        (r'\bmarket\s+(?:dominance|leadership)\b',
         "market dominance/leadership",
         'Use "one of the major players in [industry]" or "good market share".'),
        (r'\bprincipal[- ]level\s+accountabilit(?:y|ies)\b',
         "principal-level accountability",
         'Not ANB vocabulary. State management involvement directly.'),
        (r'\bdisciplined\s+drawdown\b',
         "disciplined drawdown",
         'Not ANB vocabulary. Remove — state utilization facts directly.'),
        (r'\binefficienc(?:y|ies)\b',
         "inefficiency",
         'Not ANB vocabulary. State the operational fact directly.'),
        (r'\bdefensible\s+(?:market|competitive)\s+position\b',
         "defensible market position",
         'Use "good market share" or "one of the major players in [industry]".'),
        (r'\bvolume[- ]based\s+trading\b',
         "volume-based trading",
         'Not ANB vocabulary. Describe the specific business model directly.'),
    ]
    issues = []
    for pat, phrase, fix in banned_phrases:
        m = re.search(pat, text, re.IGNORECASE)
        if m:
            issues.append(Issue(
                level="ERROR",
                code="NON_ANB_VOCABULARY",
                message=f'Uses non-ANB vocabulary: "{phrase}"',
                found=m.group(),
                fix=fix,
            ))
    return issues


def _check_bold_bullet_headers(text: str) -> Optional[Issue]:
    """Detect bold headers on bullet points -- not ANB style."""
    # Match markdown bold at start of bullet: "- **Something.**" or "- **Something:**"
    m = re.search(r'^[\s]*[-]\s*\*\*[^*]+\*\*', text, re.MULTILINE)
    if m:
        return Issue(
            level="ERROR",
            code="BOLD_BULLET_HEADER",
            message='Uses bold headers on bullet points — not ANB style',
            found=m.group().strip()[:60],
            fix='Remove bold formatting. ANB bullets are plain text starting with hyphen.',
        )
    return None


# ---------------------------------------------------------------------------
# Tier-specific checks
# ---------------------------------------------------------------------------

def _check_tier12_income_statement(text: str) -> Optional[Issue]:
    """Tier 1/2: must contain Income Statement section indicators."""
    patterns = [
        r'\b(?:revenues?|net\s+sales|sales)\b',
    ]
    for pat in patterns:
        if re.search(pat, text, re.IGNORECASE):
            return None
    return Issue(
        level="ERROR",
        code="MISSING_INCOME_STATEMENT",
        message='Missing Income Statement indicators (revenue/net sales/sales)',
        fix='Tier 1/2 financial analysis must discuss revenue or net sales.',
    )


def _check_tier12_balance_sheet(text: str) -> Optional[Issue]:
    """Tier 1/2: must contain Balance Sheet section indicators."""
    patterns = [
        r'\bTNW\b',
        r'\bleverage\b',
    ]
    for pat in patterns:
        if re.search(pat, text, re.IGNORECASE):
            return None
    return Issue(
        level="ERROR",
        code="MISSING_BALANCE_SHEET",
        message='Missing Balance Sheet indicators (TNW/leverage)',
        fix='Tier 1/2 financial analysis must discuss TNW or leverage.',
    )


def _check_tier12_transition(text: str) -> Optional[Issue]:
    """Tier 1/2: must contain 'as a result' transition."""
    if re.search(r'\bas\s+a\s+result\b', text, re.IGNORECASE):
        return None
    return Issue(
        level="ERROR",
        code="MISSING_TRANSITION",
        message='Missing "as a result" transition phrase',
        fix='Tier 1/2 text should contain "as a result" to connect analysis sections.',
    )


def _check_tier12_no_approval(text: str) -> Optional[Issue]:
    """Tier 1/2: must NOT contain approval/recommendation language."""
    approval_patterns = [
        r'\brecommend(?:ed|ation|ing)?\b',
        r'\bapproval\b',
        r'\bapprove\b',
        r'\bwe\s+(?:recommend|propose|suggest)\b',
    ]
    for pat in approval_patterns:
        m = re.search(pat, text, re.IGNORECASE)
        if m:
            return Issue(
                level="ERROR",
                code="APPROVAL_IN_ANALYSIS",
                message='Financial analysis contains approval/recommendation language',
                found=m.group(),
                fix='Remove approval language from financial analysis. It belongs in the rationale section.',
            )
    return None


def _check_tier3_closing(text: str) -> Optional[Issue]:
    """Tier 3: must contain 'based on the above' closing."""
    if re.search(r'\bbased\s+on\s+the\s+above\b', text, re.IGNORECASE):
        return None
    return Issue(
        level="ERROR",
        code="MISSING_CLOSING",
        message='Missing "based on the above" closing phrase',
        fix='Tier 3 rationale must include a "based on the above" closing.',
    )


def _check_tier3_no_analysis_transition(text: str) -> Optional[Issue]:
    """Tier 3: must NOT contain financial analysis transition pattern."""
    m = re.search(
        r'\bas\s+a\s+result\s+of\s+the\s+above.*?net\s+(?:profit|income)',
        text,
        re.IGNORECASE | re.DOTALL,
    )
    if m:
        return Issue(
            level="ERROR",
            code="ANALYSIS_TRANSITION_IN_RATIONALE",
            message='Rationale contains financial analysis transition ("as a result of the above...net profit")',
            found=m.group()[:80],
            fix='Remove the financial analysis transition. Rationale should not re-derive net profit.',
        )
    return None


def _check_tier3_banned_rationale_words(text: str) -> List[Issue]:
    """Tier 3: detect words that should never appear in rationale."""
    banned = [
        (r'\bspecifically\b', "specifically",
         'Remove "specifically" — state the fact directly.'),
        (r'\bcontractual\b', "contractual",
         'Replace "contractual" with "long-term contracts with [clients]" or name the specific requirement.'),
        (r'\bthin\b', "thin",
         'Use "low" instead of "thin" (e.g. "NPM remains low" not "NPM remains thin").'),
        (r'\bmanagement\s+fee\b', "management fee",
         'Management fee details belong in Purpose section only — remove from rationale.'),
        (r'\belevated\b', "elevated",
         'Use "high" or "still acceptable" instead of "elevated".'),
        (r'\bensuring\s+(?:stable|continuous|availabilit|operational|supply)',
         "ensuring [stable/continuous/...]",
         'State the fact directly without "ensuring". ANB uses plain statements.'),
    ]
    issues = []
    for pat, phrase, fix in banned:
        m = re.search(pat, text, re.IGNORECASE)
        if m:
            issues.append(Issue(
                level="ERROR",
                code="BANNED_RATIONALE_WORD",
                message=f'Rationale contains banned word/phrase: "{phrase}"',
                found=m.group(),
                fix=fix,
            ))
    return issues


def _check_tier3_thin_npm_acceptable(text: str) -> Optional[Issue]:
    """Tier 3: detect calling thin NPM 'acceptable' or 'good'.

    When NPM < 2%, it should NOT be called 'acceptable' in rationale.
    It should either be omitted or addressed in 'Committee to note' section.
    """
    # Find NPM values in the text
    npm_matches = re.finditer(
        r'NPM\s+(?:of\s+)?(\d+(?:\.\d+)?)\s*%',
        text,
        re.IGNORECASE,
    )
    for npm_match in npm_matches:
        try:
            npm_val = float(npm_match.group(1))
        except ValueError:
            continue
        if npm_val < 2.0:
            # Check if "acceptable" appears nearby (within 200 chars)
            start = max(0, npm_match.start() - 200)
            end = min(len(text), npm_match.end() + 200)
            context = text[start:end].lower()
            if 'acceptable' in context or 'good financial' in context:
                return Issue(
                    level="WARNING",
                    code="THIN_NPM_ACCEPTABLE",
                    message=f'NPM of {npm_val}% is thin (<2%) but described as "acceptable" — omit from supporting bullets or address in Committee to note section',
                    found=npm_match.group(),
                    fix='Remove "acceptable" language for thin NPM. Either omit from supporting bullets or use "Committee to note" section.',
                )
    return None


def _check_tier3_bullet_count(text: str) -> Optional[Issue]:
    """Tier 3: check minimum bullet count (5 for simple renewals)."""
    # Count lines starting with "- " (standard bullet format)
    bullets = re.findall(r'^[\s]*-\s+\S', text, re.MULTILINE)
    if len(bullets) < 5:
        return Issue(
            level="WARNING",
            code="LOW_BULLET_COUNT",
            message=f'Only {len(bullets)} bullets found — minimum 5 for simple renewals, 7 for complex',
            fix='Add more supporting mitigant bullets. See SKILL.md Component 3 mandatory categories.',
        )
    return None


def _check_tier3_metric_walkthrough(text: str) -> Optional[Issue]:
    """Tier 3 heuristic: detect sequential metric walkthrough pattern.

    If 4 or more out of 5 sequential metric patterns appear, it is
    likely a walkthrough rather than a rationale summary.
    """
    metric_patterns = [
        r'\b(?:revenues?|sales)\s+(?:increased|decreased|improved|declined)',
        r'\bCOGS\b.*?(?:margin|improved|increased|decreased)',
        r'\b(?:operating\s+expense|opex)\b',
        r'\b(?:interest\s+expense)\b',
        r'\b(?:net\s+(?:income|profit|loss)|NPM)\b',
    ]
    count = sum(
        1 for pat in metric_patterns
        if re.search(pat, text, re.IGNORECASE)
    )
    if count >= 4:
        return Issue(
            level="WARNING",
            code="METRIC_WALKTHROUGH",
            message=f'Detected sequential metric walkthrough pattern ({count}/5 metrics found)',
            fix='Tier 3 rationale should summarize, not walk through each metric line by line.',
        )
    return None


# ---------------------------------------------------------------------------
# Word count checks
# ---------------------------------------------------------------------------

WORD_COUNT_LIMITS = {
    2: {"min": 300, "max": 900},
    3: {"min": 200, "max": 500},
}


def _check_word_count(tier: int, word_count: int) -> Optional[Issue]:
    limits = WORD_COUNT_LIMITS.get(tier, {})
    mn = limits.get("min")
    mx = limits.get("max")
    if mn and word_count < mn:
        return Issue(
            level="WARNING",
            code="WORD_COUNT_LOW",
            message=f'Word count ({word_count}) is below recommended minimum ({mn}) for Tier {tier}',
            fix=f'Consider expanding the text to at least {mn} words.',
        )
    if mx and word_count > mx:
        return Issue(
            level="WARNING",
            code="WORD_COUNT_HIGH",
            message=f'Word count ({word_count}) exceeds recommended maximum ({mx}) for Tier {tier}',
            fix=f'Consider trimming the text to under {mx} words.',
        )
    return None


# ---------------------------------------------------------------------------
# Main validation logic
# ---------------------------------------------------------------------------

UNIVERSAL_CHECKS = [
    _check_sar_usage,
    _check_spelled_out_numbers,
    _check_banned_verbs,
    _check_because,
    _check_attributable,
    _check_minus_sign_loss,
    _check_loss_of_sr,
    _check_raw_numbers,
    _check_shareholders_equity,
    _check_tangible_net_worth,
    _check_bold_bullet_headers,
]

TIER12_CHECKS = [
    _check_tier12_income_statement,
    _check_tier12_balance_sheet,
    _check_tier12_transition,
    _check_tier12_no_approval,
]

TIER3_CHECKS = [
    _check_tier3_closing,
    _check_tier3_no_analysis_transition,
    _check_tier3_metric_walkthrough,
    _check_tier3_thin_npm_acceptable,
    _check_tier3_bullet_count,
]


def validate(text: str, tier: int) -> ValidationResult:
    """Run all applicable checks against *text* for the given *tier*.

    Returns a ValidationResult with collected errors and warnings.
    """
    word_count = len(text.split())
    result = ValidationResult(tier=tier, word_count=word_count)

    # Universal checks
    for check_fn in UNIVERSAL_CHECKS:
        issue = check_fn(text)
        if issue is not None:
            if issue.level == "ERROR":
                result.errors.append(issue)
            else:
                result.warnings.append(issue)

    # Non-ANB vocabulary check (returns a list)
    vocab_issues = _check_non_anb_vocabulary(text)
    for issue in vocab_issues:
        if issue.level == "ERROR":
            result.errors.append(issue)
        else:
            result.warnings.append(issue)

    # Tier-specific checks
    if tier in (1, 2):
        for check_fn in TIER12_CHECKS:
            issue = check_fn(text)
            if issue is not None:
                if issue.level == "ERROR":
                    result.errors.append(issue)
                else:
                    result.warnings.append(issue)
    elif tier == 3:
        for check_fn in TIER3_CHECKS:
            issue = check_fn(text)
            if issue is not None:
                if issue.level == "ERROR":
                    result.errors.append(issue)
                else:
                    result.warnings.append(issue)
        # Tier 3 list-returning checks
        for issue in _check_tier3_banned_rationale_words(text):
            if issue.level == "ERROR":
                result.errors.append(issue)
            else:
                result.warnings.append(issue)

    # Word count check
    wc_issue = _check_word_count(tier, word_count)
    if wc_issue is not None:
        result.warnings.append(wc_issue)

    return result


# ---------------------------------------------------------------------------
# Output formatting
# ---------------------------------------------------------------------------

TIER_NAMES = {
    2: "Detailed Financial Analysis",
    3: "Justification / Rationale",
}


def format_result(result: ValidationResult) -> str:
    """Format a ValidationResult into the standard output string."""
    lines = []
    sep = "=" * 60
    section_name = TIER_NAMES.get(result.tier, f"Tier {result.tier}")

    lines.append(sep)
    lines.append(f"VALIDATION RESULTS \u2014 {section_name}")
    lines.append(sep)
    lines.append(f"Word count: {result.word_count}")
    lines.append(f"Errors: {len(result.errors)} | Warnings: {len(result.warnings)}")
    lines.append(sep)
    lines.append("")

    all_issues = result.errors + result.warnings
    for issue in all_issues:
        lines.append(f"[{issue.level}] {issue.code}: {issue.message}")
        if issue.found:
            lines.append(f"        Found: {issue.found}")
        if issue.fix:
            lines.append(f"        Fix:   {issue.fix}")
        lines.append("")

    if result.passed:
        lines.append(
            f"RESULT: PASS \u2014 All checks passed for Tier {result.tier} "
            f"({result.word_count} words)"
        )
    else:
        lines.append(
            f"RESULT: FAIL ({len(result.errors)} errors, {len(result.warnings)} warnings)"
        )

    return "\n".join(lines)


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="Validate ANB proposal text against formatting rules.",
    )
    parser.add_argument(
        "--tier",
        type=int,
        choices=[2, 3],
        required=True,
        help="Section type: 2 = Detailed Financial Analysis, 3 = Justification/Rationale",
    )
    parser.add_argument(
        "--file",
        type=str,
        default=None,
        help="Path to text file to validate. Reads stdin if omitted.",
    )
    args = parser.parse_args()

    if args.file:
        with open(args.file, "r", encoding="utf-8") as f:
            text = f.read()
    else:
        text = sys.stdin.read()

    result = validate(text, args.tier)
    print(format_result(result))
    sys.exit(0 if result.passed else 1)


if __name__ == "__main__":
    main()
