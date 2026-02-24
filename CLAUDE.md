# CLAUDE.md

## What This Repo Is

ANB credit proposal drafting skill — a filesystem-based AI skill that teaches LLMs to write credit proposal sections in Arab National Bank's exact institutional style. Calibrated from 235 real proposals (100 financial analyses + 135 rationales), 7,000+ lines of rules. v7 achieves 8/8 PASS across 4 models (Gemini 3.1 Pro, GPT 5.2, Sonnet 4.6, Opus 4.6) at both temperature 0 and 1.

## Repository Structure

```
.
├── anb-proposal-writing_skill/          # The skill itself
│   ├── SKILL.md                         # Core skill definition (489 lines)
│   ├── examples/                        # 8 annotated real proposal examples
│   │   ├── fin_growth.md                # Financial analysis — growing companies
│   │   ├── fin_decline_loss.md          # Financial analysis — declining/losses
│   │   ├── fin_contracting.md           # Financial analysis — contracting firms
│   │   ├── fin_with_tables.md           # Financial analysis — with inline tables
│   │   ├── rat_renewal_clean.md         # Rationale — clean renewal
│   │   ├── rat_renewal_weak.md          # Rationale — weak financials
│   │   ├── rat_increase.md              # Rationale — facility increase
│   │   └── rat_new_borrower.md          # Rationale — new borrower
│   ├── references/                      # 11 reference docs (8,700+ lines)
│   │   ├── 00_MASTER_GUARDRAILS.md      # Universal rules
│   │   ├── 01_terminology_bank.md       # ANB-specific vocabulary
│   │   ├── 02_phraseology_patterns.md   # Sentence templates & connectors (largest file)
│   │   ├── 03_financial_analysis_style_existing.md  # Existing client narrative
│   │   ├── 04_financial_analysis_style_new.md       # New client narrative
│   │   ├── 05_structural_comparison.md  # Document structure & table types
│   │   ├── 06_deviation_justification_bank.md  # Handling weak metrics
│   │   ├── 07_formatting_standards.md   # Currency, dates, ratios
│   │   ├── 08_rationale_examples.md     # Rationale templates & category hierarchy
│   │   ├── 09_statistical_profile.md    # Calibration targets & frequencies
│   │   └── 10_common_pitfalls.md        # Worked mistakes & comparisons
│   └── scripts/
│       ├── validate_output.py           # Deterministic regex validator (751 lines)
│       └── test_validate.py             # 6 unit tests
├── combined_cleaned_markdown_output/    # 235-proposal corpus
│   ├── detailed_financial_analysis.md   # 102 extracted analyses (360 KB)
│   ├── justification_rationale.md       # 113 extracted rationales (372 KB)
│   └── JSONL/
│       ├── detailed_financial_analysis.jsonl  # 100 records, machine-readable
│       ├── justification_rationale.jsonl      # 135 records, machine-readable
│       └── JSONL_sample_examples.txt          # Annotated excerpts
├── agents_skills.io/                    # Agent Skills platform docs
│   ├── *.md                             # Skill authoring guides
│   └── OpenRouter_docs/                 # OpenRouter API reference
└── test_openrouter_v7.py                # Multi-model test harness
```

## Commands

```bash
# Validate a rationale section
python anb-proposal-writing_skill/scripts/validate_output.py --tier 3 --file output.txt

# Validate a financial analysis section
python anb-proposal-writing_skill/scripts/validate_output.py --tier 2 --file output.txt

# Validate from stdin
echo "proposal text here" | python anb-proposal-writing_skill/scripts/validate_output.py --tier 3

# Run unit tests
python -m pytest anb-proposal-writing_skill/scripts/test_validate.py -v

# Test with OpenRouter API (requires OPENROUTER_API_KEY env var)
python test_openrouter_v7.py "google/gemini-3.1-pro-preview" 0    # Gemini t=0
python test_openrouter_v7.py "openai/gpt-5.2" 1                   # GPT t=1
python test_openrouter_v7.py "anthropic/claude-sonnet-4-6" 0       # Sonnet t=0
python test_openrouter_v7.py "anthropic/claude-opus-4-6" 1         # Opus t=1
```

## Two-Section Writing System

The skill produces two structurally different outputs. Never mix them.

| Section | Tier | Organizing Principle | Tone | Word Range |
|---------|------|---------------------|------|------------|
| Detailed Financial Analysis | 2 | By metric (P&L then B/S) | Descriptive | 400-800 |
| Justification / Rationale | 3 | By argument (mitigants/strengths) | Argumentative | 200-450 |

## Critical Style Rules

- **Currency:** `SR` never `SAR`. Millions: `SR 45MM`. Thousands: `SR 667M`. Never raw numbers.
- **Verbs:** "to reach" / "to record" / "to read". Never "grew", "rose", "stood at".
- **Causation:** "mainly due to". Never "because", "is attributable to".
- **Losses:** Parentheses `(SR 5.2MM)` not minus sign.
- **Ratios:** `0.24x` in narrative, `0.24` in tables.
- **Dates:** `dd/mm/yyyy` always.
- **Vocabulary ceiling:** Every phrase must trace to corpus. No MBA/consulting vocabulary.

## Validator Architecture

`validate_output.py` is pure regex — no LLM. Two check layers:

1. **Universal checks** (both tiers): SAR usage, spelled-out numbers, banned verbs, minus-sign losses, non-ANB vocabulary
2. **Tier-specific checks:**
   - Tier 2: metric sequence, "As a result of the above" transitions, no recommendation language
   - Tier 3: component completeness (opening, bullets, closing), banned rationale words, word count bounds

Exit code 0 = PASS, 1 = FAIL.

## Test Harness

`test_openrouter_v7.py` embeds the full SKILL.md + references in a prompt, adds case data (Samir Odah Trading Co. renewal), and calls any OpenRouter-supported model. Output saved as `{model}_v7_t{temp}_output.txt`. Reasoning effort set to "high".

## Key Design Decisions

- **Corpus-only vocabulary:** No invented phrases. Everything traces to 235 real proposals.
- **Deterministic validation:** Regex, not LLM judgment. Reproducible, fast, explainable.
- **Separated workflows:** Financial Analysis and Rationale load different reference files, use different structures, different tone. Prevents cross-contamination.
- **Multi-location rule reinforcement:** Banned words appear in Red Flags, Banned Phrases table, ZERO TOLERANCE section, AND the validator. Models need rules in multiple prominent locations to comply.
