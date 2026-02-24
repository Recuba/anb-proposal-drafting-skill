# Statistical Profile — ANB Proposal Corpus (N=235)

> Data-driven calibration targets derived from 100 financial analysis and 135 rationale examples extracted from actual ANB credit proposals.

## Contents
- Financial Analysis Word Counts
- Verb Pattern Frequencies (Ranked)
- Subsection Coverage Classification
- Auditor Opening Patterns
- Rationale Word Counts
- Rationale Opening Patterns

---

## Financial Analysis (N=100)

### Word Count Targets
| Percentile | Words |
|-----------|-------|
| p25 | 434 |
| Median (p50) | 508 |
| p75 | 619 |
| Range | 118 - 948 |

**Guidance:** Target median (~508 words) for standard analyses. Use p75 (~619) for complex scenarios with tables or multiple reclassifications. Mean is 529 (stdev 147).

### Verb Pattern Frequencies (Top 15)
| Rank | Pattern | Count | Usage |
|------|---------|------:|-------|
| 1 | increased | 632 | Primary growth verb |
| 2 | decreased | 369 | Primary decline verb |
| 3 | compared to | 348 | **DEFAULT comparison** |
| 4 | vs. | 338 | Shorthand comparison (tables, parentheticals) |
| 5 | to reach | 255 | **DEFAULT result verb** — "increased X% to reach SR Y" |
| 6 | to record | 179 | Alternate result verb — "decreased X% to record SR Y" |
| 7 | compared with | 140 | Formal comparison variant |
| 8 | mainly due to | 126 | Causal connector |
| 9 | noting that | 97 | Parenthetical qualifier |
| 10 | to read | 86 | Ratio result verb — "improved to read 1.2x" |
| 11 | as a result | 78 | Consequence connector |
| 12 | improved | 72 | Positive-direction verb for ratios |
| 13 | however | 51 | Contrast connector |
| 14 | comparing to | 42 | Informal comparison (less preferred) |
| 15 | remained | 28 | Stability verb |

**Guidance:** Use "increased/decreased ... to reach SR X" as the default sentence frame. Reserve "to record" for negative outcomes. Use "compared to" over "compared with" at 2.5:1 ratio.

### Subsection Coverage
**MANDATORY (>85/100):** Receivables (100), Revenue (99), Income Statement (98), COGS (96), NPM (92), Payables (86)

**STANDARD (50-85/100):** Leverage (83), Balance Sheet (81), Net Worth (78), Operating Expenses (74), Fixed Assets (61), Bank Debt (59), Interest Expense (52), Inventory (52), Lease (52), Current Assets (52)

**CONDITIONAL (<50/100):** Related Party (40), Prepaid (40), Total Liabilities (40), Total Assets (31), Liquidity (31), Accrued Revenue (24), Cash (20), Cash Flow (5), Intangibles (5), In-house Financials (3), Deferred Revenue (2)

**Guidance:** Always include all MANDATORY subsections. Include STANDARD subsections when the client's data has material values. CONDITIONAL subsections only when specifically relevant to the credit story.

### Auditor Opening Patterns
| Pattern | Freq (%) | Template |
|---------|------:|----------|
| Analysis based on | 52% | "Based on FY[YEAR] audited financials prepared by [AUDITOR]..." |
| Audited statements obtained | 10% | "Audited financial statements for FY[YEAR] were obtained from [AUDITOR]..." |
| Provided audited statements | 10% | "[CLIENT] provided audited financial statements for FY[YEAR]..." |
| Provided FY audited | 3% | "[CLIENT] provided FY[YEAR] audited financials..." |
| Other | 25% | Varied openings (direct metric, reclassification note, etc.) |

**Guidance:** Default to "Analysis based on" (52% of corpus). Use "Audited statements obtained" when emphasizing independent sourcing. Use "Provided" variants for client-supplied statements.

---

## Rationale (N=135)

### Word Count Targets
| Percentile | Words |
|-----------|-------|
| p25 | 188 |
| Median (p50) | 282 |
| p75 | 443 |
| Range | 33 - 794 |

**Guidance:** Target median (~282 words) for standard rationales. Shorter (~188) for clean renewals, longer (~443) for complex increases or weak credits. Mean is 327 (stdev 185).

### Opening Pattern Frequencies (RECALIBRATED)
| Pattern | Freq (%) | Use When |
|---------|------:|----------|
| Other (direct context) | 44.4% | Complex cases needing bespoke framing |
| We recommend | 14.1% | **Strong credits** — direct analyst voice |
| This proposal recommends | 11.9% | Formal/institutional tone preferred |
| Approval recommended | 10.4% | Committee-directed, passive construction |
| Company background | 8.1% | **New borrowers** — establishing context first |
| Our recommendation | 7.4% | Team voice, collaborative framing |
| Relationship context | 2.2% | Long-standing client, renewal emphasis |
| Seeking approval | **1.5%** | Rare — only 2 of 135 examples |

> **CRITICAL:** "Seeking the committee's approval..." appears in only ~1.5% of the corpus. Do NOT default to this pattern. Prefer "We recommend" or "This proposal recommends" for standard cases.

### Confidence Tiers
| Tier | Count | % | Quality |
|------|------:|--:|---------|
| Gold | 98 | 72.6% | Fully structured, all arguments present |
| Silver | 29 | 21.5% | Adequate but missing some mitigants |
| Bronze | 8 | 5.9% | Minimal or poorly structured |

**Guidance:** Gold-tier examples (N=98) have median word count of 258 words. Use gold-tier patterns as the calibration target. Silver-tier often lacks collateral or relationship-history arguments.
