# ANB Proposal Drafting Skill

An AI skill that teaches language models to write credit proposal sections in Arab National Bank's exact institutional style. Built from a corpus of **235 real proposals** — 100 financial analyses and 135 rationale sections — distilled into 7,000+ lines of rules, templates, and examples.

Without this skill, models produce generic financial prose: *"SAR 71.2 million"*, *"revenue grew"*, *"attributable to"*. None of these phrases appear in real ANB analyst output. With this skill, four frontier models produce text that passes deterministic validation at both temperature 0 and temperature 1.

## Test Results (v7)

Tested on the same case (Samir Odah Trading Co. renewal) across 4 models at 2 temperatures:

| Model | Temp 0 | Temp 1 |
|-------|--------|--------|
| Gemini 3.1 Pro | PASS (257 words) | PASS (312 words) |
| GPT 5.2 | PASS (352 words) | PASS (378 words) |
| Claude Sonnet 4.6 | PASS (352 words) | PASS (344 words) |
| Claude Opus 4.6 | PASS (346 words) | PASS (356 words) |

**8/8 PASS** with 0 errors across all outputs.

### Version History

| Version | Models Passing | Key Changes |
|---------|---------------|-------------|
| v3 | 0/4 | Baseline — all models failed |
| v5 | 2/2 | Collapsed to 2-tier system, added Financial Judgment Rules |
| v6 | 4/4 | Fixed skill-validator conflicts ("thin", "elevated"), added vocabulary bans |
| v7 | 8/8 | Fixed skill announcement leak, added "strong market position" / "blue-chip" / "Net Profit Margin" bans, temperature testing |

## What the Skill Does

ANB credit proposals contain two structurally different writing sections. The skill handles both:

| Section | Purpose | Structure | Tone | Words |
|---------|---------|-----------|------|-------|
| **Detailed Financial Analysis** | Appendix 2 of the proposal | Metric walkthrough: P&L then B/S | Descriptive | 400-800 |
| **Justification / Rationale** | Committee recommendation | Argument bullets: mitigants & strengths | Argumentative | 200-450 |

Each section loads different reference files, follows different templates, and uses different language patterns. The skill's routing logic prevents cross-contamination between the two styles.

## Repository Structure

```
anb-proposal-writing_skill/          # The skill package
  SKILL.md                           # Core definition (489 lines of rules)
  examples/                          # 8 annotated real proposal examples
    fin_growth.md                    # Financial analysis — growing companies
    fin_decline_loss.md              # Financial analysis — declining revenue / losses
    fin_contracting.md               # Financial analysis — contracting firms
    fin_with_tables.md               # Financial analysis — with embedded tables
    rat_renewal_clean.md             # Rationale — clean renewal
    rat_renewal_weak.md              # Rationale — weak financials
    rat_increase.md                  # Rationale — facility increase
    rat_new_borrower.md              # Rationale — new borrower
  references/                        # 11 reference documents (8,700+ lines)
    00_MASTER_GUARDRAILS.md          # Universal formatting & vocabulary rules
    01_terminology_bank.md           # ANB-specific terms
    02_phraseology_patterns.md       # Sentence templates & connectors (1,616 lines)
    03_financial_analysis_style_existing.md   # Narrative style for existing clients
    04_financial_analysis_style_new.md       # Narrative style for new clients
    05_structural_comparison.md      # Document structure & table types
    06_deviation_justification_bank.md       # How to handle weak metrics
    07_formatting_standards.md       # Currency, dates, ratios, percentages
    08_rationale_examples.md         # Rationale templates & category hierarchy
    09_statistical_profile.md        # Calibration targets & frequencies
    10_common_pitfalls.md            # Worked mistakes & comparisons
  scripts/
    validate_output.py               # Deterministic regex validator (751 lines)
    test_validate.py                 # 6 unit tests

combined_cleaned_markdown_output/    # Source corpus
  detailed_financial_analysis.md     # 102 extracted analyses
  justification_rationale.md         # 135 extracted rationales
  JSONL/
    detailed_financial_analysis.jsonl # Machine-readable (100 records)
    justification_rationale.jsonl     # Machine-readable (135 records)
    JSONL_sample_examples.txt         # Annotated excerpts

agents_skills.io/                    # Agent Skills platform documentation
  OpenRouter_docs/                   # OpenRouter API reference

test_openrouter_v7.py                # Multi-model API test harness
```

## Quick Start

### Validate Generated Output

```bash
# Rationale section (Tier 3)
python anb-proposal-writing_skill/scripts/validate_output.py --tier 3 --file my_rationale.txt

# Financial analysis section (Tier 2)
python anb-proposal-writing_skill/scripts/validate_output.py --tier 2 --file my_analysis.txt

# From stdin
echo "This proposal is to recommend..." | python anb-proposal-writing_skill/scripts/validate_output.py --tier 3
```

Exit code `0` = PASS, `1` = FAIL. Errors explain exactly what's wrong and how to fix it.

### Test with Any Model via OpenRouter

```bash
export OPENROUTER_API_KEY=your_key_here

# Gemini 3.1 Pro, deterministic
python test_openrouter_v7.py "google/gemini-3.1-pro-preview" 0

# GPT 5.2, creative
python test_openrouter_v7.py "openai/gpt-5.2" 1

# Claude Opus 4.6
python test_openrouter_v7.py "anthropic/claude-opus-4-6" 0

# Any OpenRouter-supported model
python test_openrouter_v7.py "meta-llama/llama-3.3-70b-instruct" 0.5
```

Output saved as `{model}_v7_t{temp}_output.txt`. Then validate:

```bash
python anb-proposal-writing_skill/scripts/validate_output.py --tier 3 --file gemini31pro_v7_t0_output.txt
```

### Run Unit Tests

```bash
python -m pytest anb-proposal-writing_skill/scripts/test_validate.py -v
```

## How the Skill Works

### 1. Task Routing

When activated, the skill identifies which section to write and loads the appropriate reference files:

```
"Write a rationale"     -> Load 08_rationale_examples.md + examples/rat_*.md
"Write financial analysis" -> Load 03 or 04_financial_analysis_style_*.md + examples/fin_*.md
```

### 2. Vocabulary Ceiling

Every phrase must trace to the corpus. The skill maps common LLM outputs to actual ANB phrasing:

| Model Tends to Write | ANB Actually Writes |
|---|---|
| durable competitive advantage | good market share in their field |
| robust guarantor coverage | J&S Personal guarantee from [Name] with estimated NW of SR [X]MM |
| sustainable growth trajectory | sales increased to reach SR [X]MM |
| contractual revenue visibility | long-term contracts with [clients] |
| strong market position | one of the major players in [industry] |
| diversified revenue streams | multiple business divisions / product lines |

### 3. Formatting Rules

| Element | Correct | Incorrect |
|---------|---------|-----------|
| Currency | SR 45MM | SAR 45 million |
| Thousands | SR 667M | SR 667 thousand |
| Losses | (SR 5.2MM) | -SR 5.2MM |
| Ratios | 0.24x | 0.24 times |
| Dates | 31/12/2023 | December 31, 2023 |
| Verbs | increased to reach | grew to / rose to |
| Causation | mainly due to | because / attributable to |

### 4. Deterministic Validation

The validator (`validate_output.py`) uses pure regex matching against 40+ specific rules. No LLM judgment — results are reproducible, fast, and explainable. Two check layers:

- **Universal checks:** SAR usage, spelled-out numbers, banned verbs, minus-sign losses, non-ANB vocabulary
- **Tier-specific checks:**
  - Tier 2 (Financial Analysis): metric sequence, transitions, no recommendation language
  - Tier 3 (Rationale): component completeness, banned rationale words, word count bounds

## Corpus

The `combined_cleaned_markdown_output/` directory contains the source corpus: 235 real ANB credit proposals extracted and structured for analysis.

**Markdown files** contain the full text organized by proposal reference. **JSONL files** contain structured records with metadata:

```json
{
  "file_id": "CBDC-2023-0175",
  "section_type": "detailed_financial_analysis",
  "content": "...",
  "word_count": 440,
  "subsections_found": ["Income Statement", "Revenue", "COGS", "Net Profit"],
  "financial_years": [2021, 2022, 2023],
  "auditor_info": {"auditor_class": "B", "opinion_type": "qualified"},
  "verb_patterns": {"to reach": 2, "to record": 2, "mainly due to": 1}
}
```

## Key Design Decisions

**Corpus-only vocabulary.** No invented phrases. Every template, example, and approved phrase traces back to the 235-proposal corpus. Committee members scan for familiar patterns — novel language is a red flag.

**Deterministic validation.** The validator is regex, not an LLM. This gives reproducible, zero-latency feedback with explainable error messages. No subjective "style grade."

**Separated workflows.** Financial Analysis and Rationale are taught as completely different section types with different reference files, different organizing principles, and different tone. This prevents the common failure mode of producing metric-walkthrough logic in an argumentative section.

**Multi-location rule reinforcement.** Through iterative testing, we found that models need banned terms to appear in multiple prominent locations to comply: Red Flags section, Banned Phrases table, ZERO TOLERANCE subsection, AND the validator regex. A single mention is not enough.

**Skill-validator alignment.** The skill's own instructional text must not use banned terms, even in examples or labels. If SKILL.md says *"NPM is in the 'thin' range"* to describe a threshold, models copy *"thin"* into output despite explicit bans. Every reference file is audited for self-contradictions.

## Dependencies

- Python 3.8+
- No external packages required (validator uses only `re`, `sys`, `argparse`)
- Test harness uses `urllib` (stdlib) for API calls

## License

Private repository. Contact the repository owner for access and usage terms.
