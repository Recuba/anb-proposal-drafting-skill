---
name: anb-proposal-writing
description: Write ANB credit proposal sections in institutional style — financial narratives, purpose, facilities, deviations, auditor paragraphs, and rationale. Calibrated from 235 real proposals (100 financial analyses + 135 rationales). This skill should be used when writing or rewriting any ANB credit proposal section.
compatibility: Requires Python 3.x for validate_output.py. Designed for Claude Code or API container with code execution.
---

# ANB Proposal Writing

> **235 real proposals (100 financial analyses + 135 rationales). 7,000+ lines of rules.** A model without this skill produces "SAR 71.2 million", "revenue grew", "attributable to" — none of which appear in real ANB analyst output.

**Violating the letter of these rules IS violating the spirit.** "SR 45 million" is wrong even though the number is correct.

## Iron Law

**READ the relevant reference file BEFORE writing the first sentence.**

- On activation, announce: "Using anb-proposal-writing — reading [file] for [task]."
- IMMEDIATELY read the reference file for the current task (see routing below).
- Only AFTER reading the file, begin writing.

**No exceptions** — not for quick drafts, not because "the inline rules cover this," not because "I already know the rules." The inline rules cover formatting. The files cover **phrasing, templates, structure, and judgment calls** that cannot be memorized.

---

## When NOT to Use

- General financial writing not targeting ANB
- Internal memos, emails, or presentations
- Proposal formatting only (use the assembler pipeline instead)
- Reading/extracting data from existing proposals (use the pipeline extractors)

---

## Two-Section Writing System [STRICT]

ANB proposals contain TWO structurally different writing outputs. Identify which section BEFORE starting.

| Section | Where in Proposal | Length | Organizing Principle | Tone |
|---------|-------------------|--------|---------------------|------|
| **Detailed Financial Analysis** | Appendix 2 | 15-25 paragraphs, 400-800 words | By metric (P&L then B/S), full detail | Descriptive |
| **Justification / Rationale** | "Justification / Rationale" heading | 5-10 argument bullets, 200-450 words | By argument type (mitigants/strengths) | **Argumentative** |

**Rules:**
- Financial Analysis uses metric-walkthrough patterns. Rationale uses a **COMPLETELY DIFFERENT** structure.
- When user says "rewrite rationale" → **always Rationale workflow**. When user says "rewrite financial analysis" or "Appendix 2" → **Financial Analysis workflow**.
- Individual financial metrics may appear as BRIEF evidence within Rationale bullets — but they must NEVER be the organizing principle.

---

## CRITICAL: Section-Specific Behavioral Guards [STRICT]

### When writing a Justification / Rationale section:
- LOAD: `references/08_rationale_examples.md` FIRST, then `references/06_deviation_justification_bank.md`, then `references/02_phraseology_patterns.md` Section Z
- STRUCTURE: Organized by ARGUMENT (mitigants, strengths, guarantees) — NOT by financial metric
- TONE: Persuasive, builds a case for approval
- DO NOT produce metric-by-metric P&L/B/S walkthrough — that belongs in Financial Analysis
- DO NOT use "As a result of the above, net profit..." transitions — that is Financial Analysis language
- DO NOT walk through Revenue, COGS, GPM, NP, TNW, Leverage sequentially
- DO NOT load `references/03_financial_analysis_style_existing.md` or `references/04_financial_analysis_style_new.md`

### When writing a Detailed Financial Analysis section:
- LOAD: `references/03_financial_analysis_style_existing.md` or `references/04_financial_analysis_style_new.md`
- STRUCTURE: Organized by METRIC in strict P&L then B/S sequence
- TONE: Descriptive, objective, reports facts with numbers
- DO NOT produce approval arguments or "we recommend" language
- DO NOT include deviation justification rhetoric
- DO NOT load `references/08_rationale_examples.md`

---

## Task Routing Decision Tree [STRICT]

```
Step 1: IDENTIFY what section to write
  -> "Justification / Rationale" or "Rationale" or "Purpose & Rationale"
      -> RATIONALE WORKFLOW
  -> "Detailed Financial Analysis" or "Appendix 2 analysis" or "Financial Analysis"
      -> FINANCIAL ANALYSIS WORKFLOW
  -> "Purpose" only
      -> Load references/02_phraseology_patterns.md Section A
  -> "Risk and Mitigation"
      -> Load references/00_MASTER_GUARDRAILS.md
  -> Other section
      -> Load references/00_MASTER_GUARDRAILS.md + references/05_structural_comparison.md

RATIONALE WORKFLOW:
  1. Load references/08_rationale_examples.md FIRST
  2. Load the matching example file (use FIRST matching criterion):
     - Facility increase? -> examples/rat_increase.md
     - Weak financials (NPM < 3%, OR leverage > 5x, OR losses, OR missing FS)? -> examples/rat_renewal_weak.md
     - Clean renewal (NPM >= 3%, leverage < 3x, no losses)? -> examples/rat_renewal_clean.md
     - New borrower? -> examples/rat_new_borrower.md
     NOTE: Most renewals with low profitability or leverage deviations are WEAK, not clean.
  3. Load references/02_phraseology_patterns.md Section Z for templates
  4. Load references/06_deviation_justification_bank.md ONLY for specific
     deviation phrases if needed
  5. Follow the Rationale Section Skeleton Template below
  6. After writing, validate: python scripts/validate_output.py --tier 3
  7. Fix any flagged issues, re-validate until PASS

FINANCIAL ANALYSIS WORKFLOW:
  1. Load references/03 or references/04 depending on existing/new client
  2. Load the matching example file:
     - Revenue growing, profitable? -> examples/fin_growth.md
     - Revenue declining or losses? -> examples/fin_decline_loss.md
     - Contracting company? -> examples/fin_contracting.md
     - Need inline tables? -> examples/fin_with_tables.md
  3. Follow strict metric sequence (P&L then B/S)
  4. After writing, validate: python scripts/validate_output.py --tier 2
  5. Fix any flagged issues, re-validate until PASS
```

---

## Reference File Routing

Read ONLY what the current task requires. Files are relative to this skill directory.

| Task | File |
|------|------|
| Any proposal section — start here | `references/00_MASTER_GUARDRAILS.md` |
| Finding the right word or term | `references/01_terminology_bank.md` |
| Sentence templates, opening phrases, connectors | `references/02_phraseology_patterns.md` |
| Financial narrative — **existing client** | `references/03_financial_analysis_style_existing.md` |
| Financial narrative — **new client** | `references/04_financial_analysis_style_new.md` |
| Section order, table types, document structure | `references/05_structural_comparison.md` |
| Deviation justification **phrases** (evidence snippets) | `references/06_deviation_justification_bank.md` |
| Currency, dates, ratios, percentages | `references/07_formatting_standards.md` |
| **Rationale examples, templates, and category hierarchy** | `references/08_rationale_examples.md` |
| Statistical calibration targets | `references/09_statistical_profile.md` |
| Common mistakes, worked comparison, rationalizations | `references/10_common_pitfalls.md` |
| Financial analysis examples — growth | `examples/fin_growth.md` |
| Financial analysis examples — decline/loss | `examples/fin_decline_loss.md` |
| Financial analysis examples — contracting | `examples/fin_contracting.md` |
| Financial analysis examples — with tables | `examples/fin_with_tables.md` |
| Rationale examples — clean renewal | `examples/rat_renewal_clean.md` |
| Rationale examples — weak financials | `examples/rat_renewal_weak.md` |
| Rationale examples — facility increase | `examples/rat_increase.md` |
| Rationale examples — new borrower | `examples/rat_new_borrower.md` |

---

## Red Flags — STOP and Fix
```
SAR [amount]          -> SR [amount]
[X] million           -> [X]MM   (SR 45MM not SR 45 million)
[X] thousand          -> [X]M    (SR 667M not SR 667 thousand)
grew / rose / stood at -> increased/decreased to reach / to record / to read
is attributable to    -> mainly due to / as a result of
Tangible Net Worth    -> TNW
shareholders' equity  -> owners' equity (or TNW)
-SR 2.1MM             -> (SR 2.1MM)     (losses in parentheses)
We hereby request     -> Seeking the committee's approval to...
SR 22,000,000 (raw)   -> SR 22MM
Metric walkthrough in Rationale -> Restructure around arguments
"We recommend" in Financial Analysis -> Remove; stick to metric narrative
"specifically"            -> Remove entirely. Never use in rationale
"thin" (describing NPM)  -> "low" (e.g. "NPM remains low" not "thin")
management fee details    -> OMIT from rationale. Belongs in Purpose section only
"inefficiency"            -> Remove. State the operational fact directly
"contractual"             -> Remove. Use "long-term contracts" or name the requirement
"principal-level"         -> Remove. Not ANB vocabulary. State management fact
"disciplined drawdown"    -> Remove. Not ANB vocabulary
utilization < 75%         -> NEVER mention utilization figure. Write "Satisfactory handling of limits" with NO numbers
```

---

## Always-Apply Rules — LOW FREEDOM [STRICT]

### Currency
- **SR** in narrative. Never SAR, never "Saudi Riyals". `SAR` only in Acct. Profitability headers.
- Millions: `SR [X]MM`. Thousands: `SR [X]M`. Billions: `SR [X] Bln`.
- **MM != M.** SR 14MM = fourteen million. SR 14M = fourteen thousand.
- Never raw numbers in narrative: "SR 22,000,000" -> "SR 22MM"

### Ratios
- Narrative: `0.24x` (lowercase x, attached). Tables: `0.24` (no x).

### Percentages
- Always `%`. PD: four decimals ("0.5000%"). LGD: two decimals ("59.99%").

### Dates
- `dd/mm/yyyy` always. Financial periods: "as of 31/12/2023"

### Negative values
- Parentheses: `(SR 5.2MM)` not `-SR 5.2MM`

### Verbs
- **"to reach"** (DEFAULT, 2x more frequent) / "to record" / "to read"
- **"compared to"** (DEFAULT, 71%) / "compared with" (29%) / "vs." (secondary)
- Never: "grew", "rose", "stood at", "amounted to", "totaled"

### Causation
- **"mainly due to"** (most common), "as a result of", "attributed to"
- Never: "because", "since" (causal), "is attributable to"

### Demonstrative
- "**said** facilities", "**said** client" — not "aforementioned"

### Absolutely Banned Words in Rationale [ZERO TOLERANCE]
- **"thin"** — NEVER use. Say "low" instead (e.g. "NPM remains low" not "thin")
- **"elevated"** — NEVER use. Say "high" or "still acceptable" instead
- **"specifically"** — NEVER use. State the fact directly
- **"contractual"** — NEVER use. Say "long-term contracts with [clients]"
- **"inefficiency"** — NEVER use. State the operational fact
- **"management fee"** — NEVER in rationale. Belongs in Purpose section ONLY
- **utilization figure when < 75%** — NEVER mention the number. Just write "Satisfactory handling of limits" with NO utilization percentage

### Bullet formatting in rationale
- Plain bullets with hyphen (-). **NEVER** bold headers on bullets. No "**Strong market position through...**" — just "- The client has a good market share..."

---

## VOCABULARY CEILING [STRICT]

**Every phrase must trace to the reference files or examples. NO INVENTION.**

The model's instinct is to "improve" language with MBA/consulting vocabulary. ANB analysts use **plain, functional, repetitive** language. The same phrases appear across 150+ proposals. Committee members scan for familiar patterns. Novel language is a red flag, not an improvement.

### Before writing ANY sentence, apply this test:
> "Would an ANB analyst in CBD actually write this exact phrase?"
> If the answer is "probably not — I'm using it because it sounds more professional," **REPLACE IT** with the plain ANB equivalent from the examples.

### Banned LLM Phrases -> ANB Replacements [STRICT]

| Model tends to write | ANB actually writes |
|---|---|
| durable competitive advantage | good market share in their field |
| contractual revenue visibility | long-term contracts with [clients] |
| operational resilience | acceptable financial performance |
| robust guarantor coverage | J&S Personal guarantee from [Name] with estimated NW of SR [X]MM |
| assured collection visibility | stable and recurring revenues |
| deep execution capability | the required experience and technical skills |
| strategic positioning | good market share / one of the major players in [industry] |
| comprehensive security package | tangible security / title deeds valued SR [X]MM |
| normalized leverage | if reclassified as equity, leverage would notably improve to [X]x |
| sustainable growth trajectory | sales increased to reach SR [X]MM |
| sound financial fundamentals | acceptable financial position |
| diversified revenue streams | multiple business divisions / product lines |
| proven track record | satisfactory relationship since inception in [year] |
| robust pipeline | on hand backlog is SR [X]MM |
| strong cash generation | EBITDA of SR [X]MM |
| well-positioned to [verb] | [DO NOT USE — describe the specific advantage directly] |
| demonstrated ability to | management skills and experience in the industry |
| ensuring continuity | [DO NOT USE — state the management fact directly] |
| conferring a competitive edge | [State the agency/distributorship as fact, no editorializing] |
| principal-level accountability | [DO NOT USE — state management involvement directly] |
| disciplined drawdown | [DO NOT USE — not ANB vocabulary] |
| contractual [anything] | "long-term contracts with [clients]" or name the specific requirement |
| specifically [amount/detail] | [DO NOT USE — state the fact directly without "specifically"] |
| inefficiency / inefficiencies | [DO NOT USE — state the operational fact directly] |
| thin (describing margins) | "low" — use "NPM remains low" not "NPM remains thin" |
| management fee (in rationale) | [OMIT — management fee details belong in Purpose section only, never in rationale] |
| defensible market position | "good market share" or "one of the major players in [industry]" |
| volume-based trading | [DO NOT USE — describe the specific business model directly] |
| ensuring [stable/continuous/availability] | [DO NOT USE — state the fact directly without "ensuring"] |

### Approved Rationale Bullet Vocabulary (USE THESE)

These are the **actual phrases** ANB analysts use in mitigant bullets. Copy them:

- "Satisfactory relationship since inception in [year]"
- "The client enjoys an acceptable financial position in terms of capital structure and profitability"
- "Acceptable financial performance per FY [year] audited financials"
- "Vast experience of Mr. [Name] who is involved in the daily operation"
- "Qualified & well experienced management team"
- "The client has a good market share in their field"
- "The client is one of the major players in the [industry]"
- "Personal guarantee from Mr. [Name] with estimated NW of circa SR [X]MM"
- "J&S Personal guarantee from the owners with estimated NW not less than SR [X]MM"
- "Client currently has [N] ongoing projects valued SR [X]MM with backlog of SR [X]MM"
- "The SIMAH report is clean and does not show any instances of past dues"
- "Satisfactory handling of limits & commitment to settle obligations on time"
- "Facilities are [X]% covered by tangible security"
- "CBD generated actual gross income of SR [X]M in the past 12 months, and expected to generate SR [X]M in the coming period"
- "The client maintains average NIBs of SR [X]MM"
- "Average utilization of [X]% over the past 12 months"
- "Acceptable profitability from this relationship of around SR [X]M"

---

## Implementation Intentions

| When... | Do... |
|---------|-------|
| Writing any financial metric | Use: `[Metric] [increased/decreased] to [reach/record/read] SR [X]MM in [year] compared to SR [X]MM in [prior year] mainly due to [reason].` |
| A metric is negative or weak | Read `references/06_deviation_justification_bank.md`. Apply: fact -> cause -> "However, [mitigant]" -> qualifier. |
| Writing a purpose section | Open with: `Seeking the committee's approval to [renew/initiate/reinitiate]...` |
| Loss appears in data | Parentheses: `(SR X.XMM)`. Not minus sign, not "a loss of". |
| Writing for a new borrower | "initiate a credit relationship" — never "renew". CIF = TBO. Conduct = dashes. |
| Leverage > 4.0x | Read `references/06` for reclassification language (owner loans, related party). |
| Writing rationale / justification | Follow the Rationale Section Skeleton Template below. Load `references/08_rationale_examples.md`. |

---

## Rationale Section — Four Core Components [STRICT]

Every rationale MUST contain these four components. All three models tested produced systematically weak output when these were not enforced — this is the single most important section of the skill.

### Component 1: Opening Recommendation Statement [MANDATORY]

State WHAT is being sought (renew/increase/amend) and purpose. This frames everything. **MUST include the specific action + purpose — never generic. Do NOT include management fee details, pricing, or fee structures — those belong in the Purpose section only.**

Patterns: "This proposal is to recommend [action] the client's [facility type] for another year with same terms and conditions..." (~12%) | "We recommend to [action] client credit facility to become SR [X]MM based on the following:" (~14%) | "Approval is recommended to [action] the clients' [details]..." (~10%) | Company background lead-in (~8%). See `references/09_statistical_profile.md` for full frequencies.

### Component 2: Brief Business Context [MANDATORY]

2-3 sentences: what the company does, market position, scale (branches/divisions/product lines), key customers or differentiators (agencies, sole distributorships, long-term contracts). NOT a full background section — enough context so the committee understands who the client is. May be woven into the opening or the first bullet.

### Component 3: Supporting Reasons [MANDATORY — THE HEART OF THE SECTION]

Introduced by "Our recommendation is based on the following:" (~35%) or "CBD recommendation supported by the following:" (~15%).

**Minimum bullet count (NOT optional — hitting the minimum is REQUIRED):**

| Proposal Type | Min Bullets | Target Words |
|--------------|-------------|-------------|
| Simple renewal (same level, clean history) | 5 | 200-300 |
| Complex renewal (deviations/weak metrics) | 7 | 300-400 |
| Facility increase | 7 | 300-450 |
| New borrower | 8 | 350-500 |

**Mandatory bullet categories — include ALL that have supporting data:**

| # | Category | Include When | Stock Phrase |
|---|----------|-------------|-------------|
| 1 | Relationship history | ALWAYS (renewals) | "Satisfactory relationship since inception in [year] where the client shows full commitment and cooperation." / "The long satisfactory relationship with ANB..." |
| 2 | Business/market position | ALWAYS | "The client is one of the major players in [industry]." / "Sole agent for [brands]." / "Engaged in long-term contracts with [clients]." |
| 3 | Management quality | ALWAYS | "Vast experience of [Name] who has [X] years of experience in the industry, supported by qualified & well experienced management team involved in the daily operations." |
| 4 | Guarantee/security | ALWAYS (when present) | "J&S Personal guarantee from [full names] with estimated total NW not less than SR [X]MM." / "Facilities are [X]% covered by tangible security." |
| 5 | Account conduct / SIMAH | ALWAYS (renewals) | "Satisfactory handling of limits & commitment to settle obligations on time." / "The SIMAH report is clean and does not show any instances of past dues." |
| 6 | Profitability to ANB | WHEN DATA AVAILABLE | "CBD generated actual gross income of SR [X]M in the past 12 months, and expected to generate SR [X]M in the coming period." / "The client maintains average NIBs of SR [X]MM." / "Average utilization of [X]% over the past 12 months." |
| 7 | Forward-looking factors | RECOMMENDED | Growth plans, new contracts/agencies, backlog, market expansion, branch openings |
| 8 | Financial performance | WITH JUDGMENT | **Apply Financial Judgment Rules below** — do NOT blindly say "acceptable" |

**Each bullet MUST provide SPECIFIC data** (names, amounts, dates, percentages). Generic claims ("good financial position") without supporting specifics are insufficient.

### Component 4: Mitigants for Weaknesses [WHEN APPLICABLE]

When the client has issues, flag them and provide offsetting context:
"Committee to note, [specific negative with numbers]. However, [specific mitigant]."

**Required when:** NPM < 3% | Leverage > 3x reported | Net losses in any period | Missing FS | Revenue decline > 10%

This component is NOT needed for clean renewals with strong financials. When it IS needed, the "However" pivot must provide a SPECIFIC offsetting fact (reclassification, owner support, recovery plan) — not a vague reassurance.

### CLOSING [MANDATORY]

"Based on the above, this proposal is recommended for approval."

---

## Financial Judgment Rules for Rationale [STRICT]

When financial metrics appear in rationale bullets, apply CORRECT judgment. Do NOT blindly call any metric "acceptable."

| Metric | Range | Judgment | In Rationale |
|--------|-------|---------|-------------|
| **NPM** | < 0% | Loss | "Committee to note, the company recorded net losses..." — requires however pivot |
| | 0-2% | Low | **OMIT from supporting bullets** or use "Committee to note" section. NEVER call "acceptable" |
| | 2-5% | Acceptable | "Acceptable financial performance per FY [year] audited financials" |
| | 5-10% | Good | "Good financial performance in terms of revenues & profitability" |
| | > 10% | Strong | "Strong profitability achieved with NPM of [X]%" |
| **Leverage** | < 1x | Acceptable | "Leverage is at acceptable levels" |
| | 1-3x | Still acceptable | "still acceptable" / "still considered acceptable" |
| | 3-5x | High | "Despite high leverage..." — needs mitigant |
| | > 5x | Requires reclassification | ALWAYS: "if we reclassify dues to owners under equity, leverage would be [X]x" |
| **Revenue** | > +10% | Growth | "Sales increased by [X]% to reach SR [X]MM" |
| | ±3-10% | Stable | "remained relatively stable" — do NOT say "growth" |
| | < -10% | Decline | Flag as concern if material |
| **Utilization** | >= 75% | Satisfactory | May include utilization figure in "Satisfactory handling of limits" bullet |
| | < 75% | Low | **NEVER mention utilization figure or percentage anywhere in rationale.** Just write "Satisfactory handling of limits & commitment to settle obligations on time" with NO numbers. The 62% or any sub-75% figure must NOT appear |

**KEY RULE:** When a metric is weak (NPM < 3%, leverage > 5x, utilization < 75%), the strongest move is to OMIT it from the supporting bullets entirely and address it in the "Committee to note" section with a "However" pivot. Dressing up a weak metric as "acceptable" or "satisfactory" is the most common error across all models tested.

For real annotated examples, justification category hierarchy, and context length calibration: see `references/08_rationale_examples.md`.

---

## Standard Financial Analysis Patterns

### Income statement sequence (strict order)
Revenue / Net Sales -> COGS / Gross Profit -> Operating Expenses -> Net Profit / (Loss)

### Balance sheet sequence (strict order)
Total Assets -> Total Liabilities -> TNW -> Leverage

### Standard metric pattern
```
[Metric] [increased/decreased] to [reach/record/read] SR [X]MM in [year]
compared to SR [X]MM in [prior year] mainly due to [reason].
```

### Mitigation pattern (inline in Financial Analysis, within argument bullets in Rationale)
```
[FACT] -> [ATTRIBUTION: "mainly due to"]
-> [HOWEVER pivot] -> [MITIGANT] -> [QUALIFIER]
```

### Concession-rebuttal structures
Three pivot structures ranked by severity: "Although...however" (standard) / "Despite...in light of" (stronger) / "Notwithstanding..." (highest). See `references/06_deviation_justification_bank.md` for full patterns.

### Leverage qualifiers (ascending severity)
"very healthy" (<0.3x) -> "highly acceptable" (<0.5x) -> "acceptable" (<1x) -> "still acceptable" (1-3x) -> "Despite high leverage..." (3-5x, needs mitigant) -> reclassification language (>5x) -> "not meaningful" (negative TNW).

---

## Rationale Templates by Proposal Type

| Aspect | Existing Client (Simple) | Existing Client (Complex) | New Borrower |
|--------|------------------------|--------------------------|-------------|
| Purpose verb | "renew" | "renew/amend/increase" | "initiate a credit relationship" |
| Background | Brief (2 sentences) | Detailed (2-3 sentences) | Full narrative + NW source |
| Rationale header | "Our recommendation is based on..." | Same | Same, but more context |
| Deviation freq | ~5% | ~15-25% | ~40-50% |
| Word count | 200-300 | 300-400 | 350-500 |
| Bullet count | 5-6 | 7-8 | 8-10 |
| "Committee to note" | Rarely needed | Usually needed | Context-dependent |
| Closing | "Based on the above, this proposal is recommended for approval." | Same | Same |

**Complex = any of:** NPM < 3%, leverage > 3x, losses, facility increase, pricing change, deviation from standard terms.

## Proposal Type Quick Reference

| Element | Annual Review | New Borrower | Re-initiation |
|---------|-------------|-------------|---------------|
| CIF Number | Populated | TBO | Populated |
| Conduct of Account | Populated | "New client" / dashes | Populated |
| Purpose verb | "renew" | "initiate" | "reinitiate" |
| Financial style | `03_existing` | `04_new` | `03_existing` |

---

## Post-Writing Self-Validation [STRICT]

After writing ANY section, run the applicable checks. If ANY check fails, revise before delivering.

### If you wrote a RATIONALE section:

**Core Component Checks (ALL must pass):**
- [ ] Component 1: Opening states WHAT action (renew/increase/amend) + facility amount + purpose
- [ ] Component 2: Business context provides activity, scale, market position (2-3 sentences, not just legal form)
- [ ] Component 3: Supporting bullets meet minimum count (5 simple / 7 complex / 8 new borrower)
- [ ] Component 4: "Committee to note... However..." present IF any weak metric exists (NPM < 3%, leverage > 3x, losses)
- [ ] Closing phrase present: "Based on the above, this proposal is recommended for approval"

**Content Quality Checks:**
- [ ] Every bullet makes an ARGUMENT, not describes a metric
- [ ] Each bullet provides SPECIFIC data (names, amounts, dates) — not generic claims
- [ ] Structure organized by MITIGANT/STRENGTH type, not by P&L line item
- [ ] Does NOT contain "As a result of the above, net profit..." transitions
- [ ] Does NOT walk through Revenue, COGS, GPM, NP as main structure
- [ ] Financial Judgment Rules applied correctly: NPM < 2% NOT called "acceptable"
- [ ] Profitability to ANB bullet included (if data available: NIBs, gross income, utilization)
- **If ANY Core Component check fails: STOP and add the missing component.**
- **If Financial Judgment check fails: RESTRUCTURE the financial bullet into "Committee to note" section.**

### If you wrote a FINANCIAL ANALYSIS section:
- [ ] Follows strict P&L then B/S metric sequence
- [ ] Uses "to reach/record/read" verb patterns
- [ ] Uses "mainly due to" for causation
- [ ] Includes "As a result of the above" before NP
- [ ] Does NOT contain "we recommend" or approval arguments

### ALWAYS check (both sections):
- [ ] "SR" not "SAR" throughout
- [ ] All amounts use MM/M/Bln — no bare numbers, no "million"
- [ ] "x" on ratios in narrative only
- [ ] dd/mm/yyyy dates
- [ ] Losses in parentheses

### Automated Validation [MANDATORY after every section]

After writing, run the validator:

```
python scripts/validate_output.py --tier 2 --file [output_file]   # Financial Analysis
python scripts/validate_output.py --tier 3 --file [output_file]   # Rationale
```

- Fix all ERRORs before delivering
- Warnings are advisory — review but may be acceptable
- Re-run after fixes until PASS

**For common mistakes and a worked comparison of Financial Analysis vs. Rationale from the same data: see `references/10_common_pitfalls.md`.**

**The reference files are the authority. General financial writing knowledge is secondary. MBA/consulting vocabulary is NEVER acceptable — use ONLY corpus-attested phrases.**
