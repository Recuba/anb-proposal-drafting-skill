# ANB CREDIT PROPOSAL GENERATION: MASTER GUARDRAILS & RULES

> **Authority:** This document is the definitive style, terminology, and structural reference for any LLM generating ANB Commercial Banking Division credit proposals. Every rule herein was extracted from analysis of **150+ actual ANB proposals** spanning 2023-2025 across 40+ industries and all credit authority levels, synthesized from **7,000+ lines** of detailed analysis across 10 thematic files and 12 batch collection files.
>
> **Enforcement:** Rules marked **[STRICT]** must NEVER be violated. Rules marked **[PREFERRED]** indicate the dominant pattern with acceptable minor variation. Rules marked **[CONDITIONAL]** apply only when the stated trigger condition is met.

---

## TABLE OF CONTENTS

1. [Formatting Rules](#1-formatting-rules)
2. [Structural Rules](#2-structural-rules)
3. [Terminology Rules](#3-terminology-rules)
4. [Financial Narrative Rules](#4-financial-narrative-rules)
5. [Phraseology Rules](#5-phraseology-rules)
6. [Deviation Justification Rules](#6-deviation-justification-rules)
7. [Proposal Type Rules (New vs Existing)](#7-proposal-type-rules)
8. [Style and Tone Rules](#8-style-and-tone-rules)
9. [Quality Checklist](#9-quality-checklist)
10. [Reference Files](#10-reference-files)

---

## 1. FORMATTING RULES

### 1.1 Currency Formatting [STRICT]

| Context | Format | Example |
|---------|--------|---------|
| Narrative text - millions | **SR [X]MM** | "SR 60MM", "SR 14MM", "SR 5.5MM" |
| Narrative text - thousands | **SR [X]M** | "SR 667M", "SR 625M", "SR 130M" |
| Narrative text - billions | **SR [X] Bln** | "SR 5 Bln", "SR 1.8Bln" |
| Table headers | **SR'000'** or **SR '000'** | "Amounts in SR'000'" |
| Account Profitability headers | **SAR'000** or **SAR '000** | "amounts in SAR '000 unless otherwise indicated" |
| Expected Loss field | **SAR** | "Expected Loss Amount in SAR" |

**Critical Rules:**
- **[STRICT] MM = millions. M = thousands.** This is the most critical convention. SR 14MM = SR 14,000,000. SR 667M = SR 667,000.
- **[STRICT]** Use "SR" in ALL narrative text. "SAR" appears ONLY in Account Profitability table headers and Expected Loss fields.
- **[STRICT]** Tables show raw numbers in thousands when header says "Amounts in SR'000'" (so "10,000" in table = SR 10,000,000 actual).
- **[STRICT]** In narrative, ALWAYS use MM/M suffix. Never use raw comma-separated numbers in narrative text.
- **[PREFERRED]** No space between amount and suffix: "SR 14MM" not "SR 14 MM" (though "SR 14 MM" appears occasionally).

### 1.2 Number Formatting [STRICT]

| Amount Range | Decimal Convention | Examples |
|-------------|-------------------|----------|
| >= 10MM | Zero or one decimal | "SR 60MM", "SR 59.8MM", "SR 13.1MM" |
| 1MM - 9.9MM | One decimal typical | "SR 3.4MM", "SR 2.2MM", "SR 5.5MM" |
| < 1MM (using M) | Whole number typical | "SR 667M", "SR 625M", "SR 309M" |

**Table cells:** Always use commas for thousands: "10,000", "58,183", "173,756". No commas below 1,000.

### 1.3 Percentage Formatting [STRICT]

- **[STRICT]** Always use the **%** symbol. NEVER spell out "percent".
- **[PREFERRED]** One decimal place for financial ratios: "48.5%", "5.7%", "42.7%"
- **[PREFERRED]** Whole numbers when precise: "48%", "100%", "27%"
- **[STRICT]** PD: four decimal places: "0.5000%", "0.87%"
- **[STRICT]** LGD: two decimal places: "59.99%", "66.92%"
- **[STRICT]** Return on RWA: two decimal places: "3.70%", "7.60%"
- **[STRICT]** In SIMAH table cells, omit the % symbol (bare numbers: "57", "86")

### 1.4 Ratio Formatting [STRICT]

- **[STRICT]** In **narrative text**: use "x" suffix, lowercase, no space: "0.24x", "1.11x", "4.2x"
- **[STRICT]** In **tables**: plain decimals WITHOUT "x" suffix: "0.24", "1.67", "4.09"
- **[PREFERRED]** Two decimal places for leverage ratios: "0.24x", "1.56x"
- **[PREFERRED]** Current ratio in narrative: "X:1" format OR "Xx" format: "1.25:1" or "0.76x"

### 1.5 Date Formatting [STRICT]

- **[STRICT]** Use **dd/mm/yyyy** format (day first). NEVER mm/dd/yyyy.
- **[PREFERRED]** Hyphens in SIMAH dates: "13-09-2023", "17-09-2024"
- **[PREFERRED]** Financial period references: "as of 30-06-2024", "06-2024"
- **[PREFERRED]** FYE references: "FYE 2023", "FYE2020", "year 2023", "for the years ended 2022"
- **[STRICT]** Hijri dates: "dd/mm/yyyy H" format: "30/04/1403 H"

### 1.6 Negative Value Formatting [STRICT]

- **[STRICT]** Losses in narrative: enclose in parentheses: "(SR 2.9MM)", "(SR 34.3MM)"
- **[STRICT]** Negative margins: in parentheses: "(13%)", "(15.5%)"
- **[STRICT]** Negative amounts in tables: in parentheses: "(1,694)", "(3,238)"

### 1.7 Empty/Nil Value Formatting [STRICT]

| Representation | Usage |
|---------------|-------|
| **-** (single dash) | Most common for empty values in tables |
| **--** (double dash) | Alternative empty value |
| **---** (triple dash) | Occasional in security tables |
| **N/A** | "Not Applicable" |
| **NA** | Abbreviated N/A |
| **NIL** or **Nil** | Explicit zero (especially Cash Margin) |
| **0** | Actual numeric zero |
| **TBO** | "To Be Obtained" (new borrower securities only) |

### 1.8 Bullet Points [STRICT]

- **[STRICT]** Use hyphen **-** as the primary bullet character.
- **[STRICT]** Numbered lists: "1-", "2-", "3-" (hyphen after number) OR "1.", "2.", "3."
- **[STRICT]** No asterisks, dots, or arrows for bullets.
- **[PREFERRED]** Sub-bullets are rare; indentation is not used.

### 1.9 Days Format [PREFERRED]

- DOH values: "[X] days" - always whole numbers: "551 days", "7 days", "64 days"
- Alternative: "DOH at 139 vs 32 in 2021"

---

## 2. STRUCTURAL RULES

### 2.1 Mandatory Section Order [STRICT]

Every proposal MUST contain these sections in this exact order:

1. Header Bar Table (Client/Group Name, Ref No, Date)
2. Credit Authority Metadata Table
3. Total Exposure Table
4. Purpose
5. Account Strategy
6. Ownership/Nationality Table
7. Nature of Business / Legal Status / CR Details
8. Financial Highlights Table
9. SIMAH Borrower Table
10. SIMAH Guarantor Table(s) **[CONDITIONAL: when guarantors exist]**
11. Facilities with Other Banks Table
12. Facilities with ANB Table
13. Group Summary Sheet
14. Affiliates/Subsidiaries Table
15. Facility Details Table
16. PD/LGD/Expected Loss
17. Security/Collateral - Tangible Securities Table
18. Security/Collateral - Intangible Securities Table
19. Covenants **[CONDITIONAL: when covenants imposed]**
20. Account Profitability Table
21. Customer Statistics Table
22. Cross-Selling Opportunities **[CONDITIONAL: primarily new borrower]**
23. Justification / Rationale
24. Project Tables **[CONDITIONAL: contracting/construction/project-based]**
25. Financial Summary
26. Update on IFS **[CONDITIONAL: when in-house financials available]**
27. Conduct of Account
28. Management Table
29. Competition/Industry
30. Risk and Mitigation Table
31. Conclusions/Recommendations
32. Recommendations/Approval of Business Unit (signature table)
33. Comments/Recommendations/Approval of Credit Review (signature table)
34. SCC Recommendation/Decision **[CONDITIONAL: SCC-level authority only]**
35. Appendix #1: Company Background
36. Appendix #1: Sales/Selling Policy **[CONDITIONAL: trading/manufacturing]**
37. Appendix #1: Purchasing Policy **[CONDITIONAL: trading/manufacturing with LCs]**
38. Appendix #1: History of the Relationship
39. Appendix #2: Detailed Financial Analysis
40. Appendix #2: Income Statement
41. Appendix #2: Balance Sheet
42. Appendix #2: Capital Structure / Net Worth
43. Entity Information / Rating / MRA Tables **[CONDITIONAL]**

### 2.2 Page Header/Footer Bars [STRICT]

- **[STRICT]** The repeating header bar appears between every major section group:
  ```
  | Client Name | [Company Name] | Ref No. | [Ref Number] | Date | dd/mm/yyyy |
  ```
- **[STRICT]** First occurrence uses "Client/Group Name" (or "Client(s)/Group Name" in 2025 template)
- **[STRICT]** Recurring occurrences use "Client Name"
- **[PREFERRED]** Header bars appear as doubled rows (two identical rows stacked)
- **[STRICT]** Must appear before: Facility Details, Account Profitability, Conduct of Account, Business Unit Approval, Credit Review Approval, Appendix #1, Appendix #2

### 2.3 Table Structure Rules [STRICT]

**Total Exposure Table:** 7 columns: blank, General, Contract Specific, One-Off(LCs/LGs), MTLs, Total Exposure, Tangible Security. Two rows: Existing, Proposed.

**Financial Highlights Table:** Dual-panel layout. Left panel (Income Statement): Net Sales, NOP, Other Income, Interest Expenses, Net Profit, EBITDA, Receivables-DOH, Inventory-DOH, Payables-DOH. Right panel (Balance Sheet): Total Bank Debt, Lease Obligations, CPLTD, Withdrawals (%of NP), Total Investments, TNW, Leverage (TL/TNW), Contingent Liabilities.

**SIMAH Table:** Two date columns (previous and current pull), each split into All Banks and ANB, each with Limit/Utiliz./% sub-columns. Rows: Direct, Indirect, Total. Footer: Total Past Dues, Aggregate bounced checks, Remarks.

**Account Profitability Table:** Rows: Interest Income (Funded), Trade Fees (LC/LG), TBS/ANB Capital, Treasury income (FX), Income from NIBs, Management fees, Total Gross Income, Return on RWA, Current Average utilization (%), Ancillary business (if any). Columns: Actual Profitability, %, Projected Profitability, %.

**Facility Details Table:** Columns: Facility No. + Status, DETAILS (multi-line), Facilities (Existing, O/S, Proposed). Sub-rows for Pricing (Existing, Proposed). Footer: Total (Customer), Grand Total (Group), PD%, LGD%, Expected Loss.

**Risk and Mitigation Table:** Always two columns: "Description of Risks" | "Mitigating factors". Typically 2-4 risk rows.

### 2.4 Appendix Rules [STRICT]

- **[STRICT]** Appendix #1 ALWAYS contains: Company Background (boxed heading), History of the Relationship
- **[CONDITIONAL]** Appendix #1 may contain: Sales/Selling Policy, Purchasing Policy
- **[STRICT]** Appendix #2 ALWAYS contains: Detailed Financial Analysis (boxed heading), Income Statement, Balance Sheet (Current Assets/Non-Current Assets/Current Liabilities/Non-Current Liabilities), Capital Structure / Net Worth
- **[STRICT]** Boxed headings use single-cell table format:
  ```
  +---------------------+
  | Company Background: |
  +---------------------+
  ```

### 2.5 Approval Chain [STRICT]

| Level | Business Unit Signatories |
|-------|--------------------------|
| Level 1 | RM + Team Leader |
| Level 2 | Assistant RM + Team Leader + Regional Head |
| Level 3 | Senior Credit Analyst + RM + Team Leader + Regional Head |
| Level 4 | Senior Credit Analyst + RM + Team Leader + Regional Head + Head of Commercial Banking |
| SCC | Same as Level 4 + Credit Group + SCC Committee |

---

## 3. TERMINOLOGY RULES

### 3.1 Approved Terms Only [STRICT]

- **[STRICT]** Use ONLY terms found in `01_terminology_bank.md` (17 categories, 250+ approved terms). Do not introduce new financial terms, abbreviations, or jargon.
- **[STRICT]** The following abbreviations are pre-approved and may be used without first-use expansion: SR, MM, M, Bln, NP, NPM, GPM, COGS, TNW, A/R, A/P, STL, LCs, LGs, BB, PB, APB, OD, STT, MTT, SIMAH, SIBOR, SAMA, DOH, EBITDA, PD, LGD, FRR, ORR, CBD, PBD, CIF, CR, DSCR, RORWA, RWA, NIBs, TBS, CFO, MTL, RSTL, ACK, FLA, CPLTD, ECL.
- **[STRICT]** The word "said" is used as a formal demonstrative adjective: "said amount", "said STLs", "said receivables", "said risk". This is ANB standard and MUST be replicated.
- **[STRICT]** "subject" refers to the client: "subject client", "subject company"
- **[STRICT]** "a/m" means "above-mentioned": "the a/m client"

### 3.2 Forbidden Language [STRICT]

The following MUST NEVER appear in a proposal:

- First person singular ("I recommend") - always use "we" or "CBD"
- Emotional language ("excited", "thrilled", "worried", "concerned")
- Unqualified superlatives ("best company", "most successful") - only factual superlatives with evidence
- Future guarantees ("will definitely improve", "guaranteed to grow")
- Negative language about ANB competitors
- Informal language or slang
- The word "percent" (always use %)
- Direct criticism of management (risks attributed to market/external factors)
- "SAR" in narrative text (always "SR")
- Raw comma-separated numbers in narrative (always use MM/M suffix)

### 3.3 Interchangeable Verb Triplet [STRICT]

The verbs **"to record"**, **"to reach"**, and **"to read"** are used interchangeably throughout ANB proposals for describing financial values. This is a distinctive ANB CBD idiom. All three are acceptable:

- "COGS increased **to read** 48% in 2023"
- "Revenue increased **to reach** SR 60MM"
- "NPM decreased **to record** 5.7%"

**[STRICT]** Do NOT "correct" "to read" to "to reach". Both are standard ANB CBD style.

### 3.4 Comparison Connectors [PREFERRED]

In order of frequency/preference:
1. **"vs."** - most common: "SR 20MM in 2023 vs. SR 25MM in 2022"
2. **"compared to"** - very common: "compared to SR 25MM in 2022"
3. **"comparing to"** - frequent: "comparing to SR 263MM in 2022"
4. **"as compared to"** - moderately common
5. **"compared with"** - less common
6. **"(was: SR XMM in year)"** - Farhan Syed style only
7. **"in the preceding year"** - formal style

---

## 4. FINANCIAL NARRATIVE RULES

### 4.1 Two-Tier Financial Narrative System [STRICT]

Every proposal uses a two-tier system:
- **Financial Summary** (in main body / Justification section): Condensed version with 4-8 bullet points
- **Detailed Financial Analysis** (in Appendix #2): Full analysis with all line items, breakdowns, aging tables

The summary mirrors the detailed analysis but is more concise, often using identical sentences.

### 4.2 Income Statement Flow [STRICT]

The income statement narrative MUST follow this top-down flow:

1. **Revenue** (always first)
2. **COGS / COGS margin** (always second)
3. **Gross Profit / GPM** (sometimes merged with COGS, sometimes separate)
4. **Operating Expenses / G&A** **[CONDITIONAL: when material or changed significantly]**
5. **Other Income** **[CONDITIONAL: when present and material]**
6. **Interest Expense** **[CONDITIONAL: when the company has funded facilities]**
7. **Net Profit / NPM** (always last, signaled by transition phrase)

**[STRICT]** The transition phrase "As a result of the above" or "Based on the above" or "Due to the above" MUST precede the Net Profit discussion.

### 4.3 Balance Sheet Flow [STRICT]

Balance sheet items follow this order (not all appear in every proposal):

**Current Assets (in order):**
1. Cash / Cash balance
2. Accounts Receivable (A/R) - always the most detailed discussion
3. Unbilled Revenue / Accrued Revenue **[CONDITIONAL: project-based]**
4. Inventory
5. Prepaid expenses / Advance payments

**Fixed Assets:**
6. Net Fixed Assets / PP&E

**Current Liabilities:**
7. Short-term bank debt / STLs
8. Accounts Payable (A/P)
9. Advance payments from customers
10. Accrued expenses

**Long-term Items:**
11. Long-term debt / MTLs
12. Loans from shareholders/related parties

**Capital Structure:**
13. Tangible Net Worth (TNW)
14. Leverage (TL/TNW)
15. Working Capital
16. Current Ratio / Quick Ratio

### 4.4 Mandatory Financial Analysis Elements [STRICT]

- **[STRICT]** Always pair NP with NPM in parentheses: "SR 3.4MM (NPM 5.7%)" or "SR 12MM (4.4%)"
- **[STRICT]** Always discuss TNW and Leverage together in the same bullet or consecutive bullets
- **[STRICT]** Always include collection confirmation when discussing A/R:
  - "Client confirmed [verbally/via written confirmation] that they have collected X% of said receivables"
  - "100% collected as per client"
  - "Noting that, said amounts were collected during [year] as informed by the client"
- **[STRICT]** Always include A/R aging table when discussing receivables in detail
- **[STRICT]** Always state auditor name, ANB classification, and opinion type before financial analysis
- **[STRICT]** In-house analysis MUST be shorter (3-6 bullets) than audited analysis (8-15 bullets)

### 4.5 Revenue Analysis Patterns [PREFERRED]

**Revenue increase:**
> "[Revenue/Net sales/Sales] [increased/grew] [by X%] [to reach/to record/to read] SR [X]MM [in year] [compared to/vs./as compared to] SR [X]MM in [year] [due to/mainly due to REASON]"

**Revenue decrease:**
> "[Revenue/Sales] [decreased/declined] [by X%] [to reach/to record/to read] SR [X]MM [compared to/vs.] SR [X]MM in [year] [mainly due to REASON]"

**Revenue stable:**
> "[Revenue/Sales] [slightly increased/remained at the same level/maintained its level] [at SR XMM]"

**Annualized (for partial year in-house):**
> "[Revenue] recorded SR [X]MM and if annualized it will [record/reach] SR [X]MM compared to SR [X]MM in [year]"

**Key vocabulary for direction:**
- Increase: "increased by X%", "grew by X%", "posted X% growth", "significantly increased", "slightly increased"
- Decrease: "decreased by X%", "declined by X%", "dropped by X%", "witnessed a rapid decline"
- Stable: "maintained at its levels", "remained at the same level", "slightly increased"

### 4.6 COGS/GPM Analysis Patterns [PREFERRED]

> "COGS [margin] [increased/decreased/improved] to [read/reach/record] [X]% [in year] [vs./compared to/comparing to] [X]% in [year] [due to REASON]"

> "Thus, GPM [slightly] [decreased/increased/improved] to [read/record] [X]% in [year] vs. [X]% in [year]"

**Key vocabulary:**
- "COGS margin improved" = costs went DOWN (favorable)
- "COGS margin increased" = costs went UP (unfavorable)
- "COGS was improved despite decrease in revenue" = positive spin on cost control

### 4.7 Net Profit Analysis Patterns [PREFERRED]

**Profit (positive):**
> "[As a result of the above/Due to the above/Based on the above], [NPM/the company posted/recorded] [net profit/NP] [of/at] SR [X]MM [(NPM:] [X]%[)] [in year] [vs./compared to] [SR XMM/X%] [in year]"

**Loss:**
> "As a result of the above, the company posted a net loss of [(]SR [X]MM [or/([X]%)[)]"

**[STRICT]** Losses MUST be enclosed in parentheses: "(SR 2.9MM)" or "(13%)"

### 4.8 TNW/Leverage Analysis Patterns [PREFERRED]

**TNW change:**
> "TNW [increased/decreased] [by X%] [to/reaching] [read/record] SR [X]MM [in year] [comparing with/compared to/from] SR [X]MM in [year] due to [retaining X% of NP / full retention of profit / withdrawals of SR XMM]"

**Leverage (always immediately after TNW):**
> "[Therefore/As a result/Due to that], leverage ratio [improved/recorded/increased] [to record/at] [X]x in [year] [compared to/vs.] [X]x in [year]"

**[STRICT]** When leverage is high due to related party debt, ALWAYS note:
> "Noting that leverage is acceptable considering that X% of the liabilities are in the form of loans from the owners to support the company with no interests and maturity date"

OR:
> "if loans from related party is classified as owners account under equity, leverage ratio will notably improve to [X]x"

### 4.9 Auditor Statement Patterns [STRICT]

Must include: (1) auditor name, (2) ANB classification, (3) opinion type.

**Standard pattern:**
> "The financial analysis below is based on the [audited] financial statements for year [YYYY] which are audited by [Auditor Name] ([Classification] as per ANB's approved auditor's list) who rendered an [unqualified/qualified] opinion."

**SIMAH-sourced pattern:**
> "Provided audited financials for year [YYYY] through SIMAH portal audited by [Auditor Name] ([Classification]) who issued an unqualified opinion."

**Transition phrase after auditor statement:**
> "The financials revealed the following:" OR "which revealed the following:" OR "highlighting the following:"

### 4.10 Analyst Style Variants [PREFERRED]

Three writing styles are identified across ANB CBD:

**Standard CBD Style (majority of proposals):**
- Uses "to reach/read/record" construction
- Comparison with "vs." or "compared to"
- "mainly due to" as primary causal connector

**Farhan Syed Style (Burgerizzr, SFFECO, Shield, and widely adopted):**
- Uses "(was: SR XMM in year)" parenthetical pattern consistently
- **Note:** Now documented as widely adopted beyond Farhan Syed - appearing in almolhaq, AlHajaj, TDCO, Aied Dohim, and many 2025 proposals
- More structured with explicit subheadings
- Uses "(constituting X% of total assets)" for context
- Includes cash flow analysis as standard

**Credit Group Style (Al-Sudairy group: Manzumat, Jadwalean, Al-Jazerah):**
- Characterized by group NIBs disclosure across related entities
- One-line rationale format
- Precise backlog formula with 0138 account collections
- Group exposure cross-references

**[PREFERRED]** Default to Standard CBD Style unless specifically modeling another style.

### 4.11 Covenant and Financial Condition Reporting [CONDITIONAL]

**[CONDITIONAL: when financial covenants exist]**

**Compliance disclosure:**
> "Complied as per audited FS FYE [YYYY]"

**Non-compliance / Breach:**
> "Breach fee of [0.25%/0.50%/1.00%] p.a. on total exposure to be deducted from the account"

**Standard covenant types:** leverage ceiling, withdrawal cap (% of NP), minimum revenue routing to ANB, minimum deposit balance

### 4.12 Backlog and Project Pipeline Reporting [CONDITIONAL]

**[CONDITIONAL: contracting/construction/project-based companies]**

**Standard backlog disclosure:**
> "On hand backlog is SR [X]MM [from X projects] with collection through ANB 0138 project account of SR [X]MM"

**Forward-looking:**
> "The client has a healthy backlog of SR [X]MM ensuring revenue visibility for [X] years"

---

## 5. PHRASEOLOGY RULES

### 5.1 Purpose Section Opening [STRICT]

**Existing/Renewal:**
> "Seeking the committee's approval to [renew/renew and increase/renew and decrease] [client/client's] credit facilities [for another year with same terms and conditions] [as follows:]"

**New Borrower:**
> "Seeking [the] committee's approval to [initiate a credit relationship with/establish a new credit relationship with] [CLIENT] through granting [them/the company] [FACILITY] amounting to SR [X]MM"

**[STRICT]** MUST start with "Seeking" pattern. Alternative: "Approval of the credit committee is sought to..."

### 5.2 Causal Connectors [STRICT]

In order of frequency (all approved):
1. **"mainly due to"** - MOST frequent overall (5-10 times per proposal)
2. **"due to"** - second most frequent (8-15 times per proposal)
3. **"due mainly to"** - common variant
4. **"in light of"** - moderate frequency
5. **"in view of"** - moderate frequency
6. **"because of"** - less common
7. **"which is mainly due to"** - subordinate clause form
8. **"in line with"** - for alignment: "in line with growth in sales"

### 5.3 Transition Phrases [STRICT]

**Result/Consequence (before Net Profit):**
- **"As a result of the above,"** - MOST COMMON (virtually every proposal)
- "Due to the above,"
- "Based on the above,"
- "Based on aforesaid,"
- "As a result,"

**Noting/Mentioning (for supplementary context):**
- **"Noting that,"** - VERY COMMON
- "It is to be noted that"
- "Worth to mention that" / "It is worth mentioning that"
- "Committee to note that" - formal risk-flagging device
- "To note," / "To note:"

**Contrast/Concession:**
- **"However,"** - VERY COMMON for introducing mitigating factors
- "Despite" (rare)
- "Although" (rare)

**Addition:**
- "In addition," / "In addition to"
- "Furthermore," / "Moreover,"
- "along with" / "coupled with"

**Sequence:**
- "Hereunder" - common in financial sections
- "The following table shows..."
- "which revealed the following:"
- "detailed as follows:"

### 5.4 Recommendation Closing [STRICT]

**Standard closing (ALL proposals):**
> "Based on the above, this proposal is recommended for approval."

**Alternatives (all approved):**
- "In view of the above, we recommend approval as proposed."
- "Proposal is recommended for approval."
- "Annual Review is recommended for approval."
- "CBD recommends [action] based on the above."

**Credit Review approval:**
- "Approved as proposed by CBD."
- "Approved as proposed by CBO."

### 5.5 Account Strategy Phrases [PREFERRED]

**Existing:**
- "Maintain the relationship with the client"
- "Our account strategy is to grow our relationship"
- "Our account strategy is to renew the working capital facilities at the same level"
- "ANB strategy is to grant credit facilities individually for specific projects"
- "Our strategy is to exit the relationship" **[CONDITIONAL: distressed clients]**

**New:**
- "Our strategy is to finance [activity] via proposed limits"
- "Establish new banking relationship with the client"
- "Our account strategy is to commence the relationship with the client"
- "Our strategy is to be the main bank of the client"

**New - Conditional (project-specific):**
- "Our account strategy is to finance viable projects on a case by case basis in view of 1) tangible security 2) shareholder's continuous support 3) satisfactory account conduct"

### 5.6 Re-initiation / Reinstatement Language [CONDITIONAL]

**[CONDITIONAL: when client previously had and lost ANB facilities]**

- "Seeking the committee's approval to re-initiate the client's credit relationship"
- "Seeking committee's approval to re-establish the credit relationship with [CLIENT]"
- "Seeking committee's approval to reinstate the client's relationship with ANB"
- "The client's previous facilities were cancelled in [YEAR] due to [REASON]"

**Metadata convention:** Borrower since field uses asterisk: "Borrower since: 2024*" with footnote explaining prior relationship.

### 5.7 Proceeds Routing and Revenue Assignment [PREFERRED]

- "The client undertakes to route [X]% of proceeds through ANB"
- "Acknowledged assignment of proceeds (ACK) from [PROJECT/CLIENT]"
- "Collection to be routed through the client's ANB 0138 project account"
- "Revenue routing undertaking of no less than SR [X]MM annually"

### 5.8 Company Introduction Patterns [PREFERRED]

> "[Company] is a [limited liability company/sole proprietorship/one-person Co./closed joint stock company], established in [YEAR] in [CITY], Saudi Arabia, under CR No. [CR_NO] [dated DATE] with a paid in capital of SR [X]M"

> "[Company] was established in [YEAR] as a [legal status] with a paid in capital of SR [X]M."

### 5.9 Risk Mitigation Language [PREFERRED]

**Standard patterns:**
- "The risk is mitigated by [FACTOR]"
- "Mitigated by [FACTOR]"
- "However, it is mitigated by knowing that [EXPLANATION]"
- "Said risk exists as [CONTEXT]. The mitigation as follows:"

**Common mitigation factors (approved language):**
- "client was able to gain market share evidenced by the increase in the revenue"
- "the client management skills and experience in the industry"
- "Strong financial position in terms of profitability and capital structure"
- "Personal guarantee from [owner] with estimated NW of SR [X]MM"
- "client's DOH is [X] days which is considered acceptable"
- "Additionally, the client's credit facilities are secured by tangible securities"

### 5.10 Owner/Guarantor Net Worth Phrases [PREFERRED]

- "High net worth of the owner (around SR [X]MM)"
- "The owners are highly honorable and committed with high net worth exceeding [X] [billion/million] as per [PBD/client's statement]"
- "Estimated net worth of Mr. [Name] is not less than SR [X]MM as per [source]"
- "J&S Personal guarantee from the owners with estimated NW not less than SR [X]MM"
- "Personal guarantee from Mr. [Name] with estimated NW of circa SR [X] bln"
- "Guarantor NW over SR [X]Bln"

### 5.11 Collection Confirmation Phrases [STRICT]

Every A/R discussion MUST include a collection confirmation. Approved patterns:
- "Client confirmed [verbally/via written confirmation] that they have collected [X]% of said receivables [during year]"
- "100% collected as per client"
- "Noting that, the said amounts were collected during [year] as informed by the client"
- "Reportedly, full amount has been collected as of date"
- "As confirmed by the client, they have collected 100% of the receivables during [year]"
- "Committee to note that, anb has received SR [X]MM through the client's [account] from [date] until [date]"

### 5.12 SIMAH Commentary Phrases [PREFERRED]

**Past dues present:**
> "SIMAH report shows [PDs/an overdue amount] [for total amount of] SR [X]MM [for X days/overdue by X days] [payable to ENTITY]. However, the client [confirmed/justified] that [EXPLANATION]."

**Clean report:**
> "The SIMAH report is clean and does not show any instances of past dues, bounced cheques and unsettled defaults."

**No existing facilities (new borrower):**
> "SIMAH report shows no existing banking facilities, positioning ANB to be the main banking partner."

### 5.13 Credit Checking Response Phrases [PREFERRED]

Standard bank responses (use only these):
- "We have a credit relationship but are unable to comment"
- "Respectable and considered good for normal business purposes"
- "Highly respectable and considered good for normal business purposes"

---

## 6. DEVIATION JUSTIFICATION RULES

### 6.1 Structure of Deviation Justifications [STRICT]

Every year-over-year financial change MUST include a justification using the pattern:
> "[Metric] [direction verb] [to value] [comparison] [due to / mainly due to REASON]"

### 6.2 Approved Justification Categories [STRICT]

Use ONLY these categories when justifying financial deviations:

| Category | When to Use | Example Phrases |
|----------|-------------|-----------------|
| **Market/Demand** | External market forces | "due to the decrease in market demand", "due to overall market improvement", "due to stable market conditions", "due to general slowdown in the market" |
| **Pricing/Cost** | Raw material, shipping, interest rates | "due to increase in raw materials cost", "due to higher cost of funds", "due to decrease in selling price", "due to higher SIBOR rate" |
| **Project Pipeline** | Contract awards, completion | "due to increase in awarded projects", "due to completion of certain projects", "due not awarding new projects", "due to awarding new projects with government" |
| **Volume/Sales Mix** | Sales volume changes | "due to increase in demand on the company's products", "due to higher sale of [products]", "in line with growth in sales" |
| **Operational Efficiency** | Internal cost control | "due to management ability to control on overall costs", "due to good control over direct expenses", "due to company's strategy to reduce stock level for cost efficiency" |
| **Owner/Shareholder Support** | Capital injection, retention | "due to retaining X% of NP", "mainly due to full retention of profit", "due to increase in paid in capital", "due to injection from the owners" |
| **Collection/Settlement** | Receivable/debt actions | "due to improved collections", "due to regular settlement of MTTs", "reflecting speedy collection" |
| **COVID/External Shock** | Pandemic, regulatory | "due to COVID-19 restrictions", "schools fully re-opened post covid-19 restrictions" |
| **Competition** | Market competition | "due to fierce competition in the market", "due to continuing increase of competition" |
| **Growth/Expansion** | New branches, products | "due to opening of new branches", "due to expansion in product lines" |
| **Regulatory/Government** | Government policy | "driven by Kingdom's Vision 2030", "as many projects were paused due to reevaluations from the ministry" |
| **Seasonal/Cyclical** | Business seasonality | "due to seasonal nature of the business" |

### 6.3 Softening/Positive Spin Language [PREFERRED]

When presenting negative financial changes, use these approved softening patterns:

**Collection assurance:**
- "Given that, around [X]% of said A/R's were collected during [period]"
- "As confirmed by the client, they have collected 100% of the receivables during [year]"
- "the client confirmed that they collected [X]% of said amount during [year]"

**Cost control spin:**
- "which shows client ability in controlling cost"
- "due to good control over direct expenses"
- "due to company's strategy to reduce stock level for cost efficiency"

**Owner support:**
- "The owners are supporting the business"
- "mainly due to full profit retention in the business"
- "after increasing the paid in capital"

**"However" balancing:**
- "However, leverage ratio improved to record [X]x"
- "However, such withdrawal did not affect the company's leverage"
- "However, it is to be noted that the client has long standing relationships with their customers"

**Related party reclassification (for high leverage):**
- "if we reclassified the amounts leverage would be [X]x"
- "Noting that [X]% of the liabilities are due from related (mother company) without maturity date and interest"
- "if loans from related party is classified as owners account under equity, leverage ratio will notably improve"

### 6.4 TM/RAC Deviation Justifications [STRICT]

**[STRICT]** Formal TM/RAC deviations (flagged in the Deviation annex) require specific justification language:

| Deviation Type | Standard Justification Pattern |
|----------------|-------------------------------|
| High limits vs. revenue | "Facilities are project-specific and self-liquidating" + ACK/collateral coverage |
| Project size vs. client size | "Mitigated by J&S guarantee from [guarantor] with NW of SR [X]MM" |
| No financials (newly established) | "Activation condition: receipt of audited FS for first operating year" |
| Accumulated losses | "Client in pre-operational phase; losses represent setup costs" |
| PEP guarantee | Full disclosure with PEP name and relationship context |
| Reduced security coverage | Explicit coverage percentage with reasoning: "[X]% coverage justified by [prime location/government backing/guarantor NW]" |

### 6.5 Auditor-Related Deviation Language [CONDITIONAL]

**[CONDITIONAL: when auditor is not on ANB approved list or has qualified opinion]**

- "Not listed as per ANB internal auditor's list. However, the auditor issued an unqualified opinion."
- "Client has been requested to change to an ANB-listed auditor and has committed to do so by FYE [YYYY]."
- "CBD contacted the client and they confirmed the change of auditor to [Name] starting FYE [YYYY]."
- "Qualified opinion relates to [specific item]. CBD comment: [mitigating explanation]."

### 6.6 Deviation Justification Bank Reference [PREFERRED]

For comprehensive examples of actual justification phrases by metric and direction, see `06_deviation_justification_bank.md` which contains **500+ real justification phrases from 100+ proposals** across 10 categories including TM/RAC deviations and auditor-related language.

---

## 7. PROPOSAL TYPE RULES

### 7.1 Existing/Annual Review Proposals [STRICT]

**Metadata fields:**
- Proposal type: "Annual Review"
- Borrower since: [Year, e.g., "2015"]
- Existing RR: Populated (e.g., "5", "7F", "7E")
- Last Annual Review Date: Populated date
- Renewed until: Populated date
- CIF Number: Assigned number

**Facility status labels:** "Renew", "Renew & Increase", "Renew & Decrease", "Renew & Increase & Amend"

**Total Exposure Table:** Both Existing and Proposed rows populated.

**Account Profitability:** Both "Actual Profitability" and "Projected Profitability" columns filled.

**Customer Statistics:** Populated with Recent and Previous transaction volumes.

**Conduct of Account:** Populated with actual behavior data, incidents, remarks.

**History of the Relationship:** Multi-paragraph narrative describing year-by-year events.

**Purpose framing:** "renew", "maintain", references to existing track record.

**Conclusions framing:** "renew facilities for another year", references relationship history.

**Recommendation support points:**
1. Satisfactory/long relationship with ANB
2. Client's commitment to obligations
3. Qualified/experienced management team
4. Personal guarantee with net worth
5. Acceptable financial position
6. ANB profitability from the relationship

### 7.2 New Borrower Proposals [STRICT]

**Metadata fields:**
- Proposal type: "New Borrower"
- Borrower since: "New" or year of proposal
- Existing RR: "-" or "NA"
- Last Annual Review Date: "-" or "NA"
- Renewed until: "-" or "NA"
- CIF Number: "TBO" or assigned

**Facility status labels:** "Grant" or "New"

**Total Exposure Table:** Existing row = all zeros/dashes. Only Proposed populated.

**Account Profitability:** "Actual Profitability" column = all dashes. Only "Projected Profitability" populated.

**Customer Statistics:** All values = dashes. Note: "new relationship"

**Conduct of Account:** All checkboxes blank or "-". Remark: "New relationship" or "NA" or "New client"

**History of the Relationship:** "New" or "New relationship" or omitted entirely.

**Security Date Executed:** "TBO" (To Be Obtained)

**Purpose framing:** "initiate a credit relationship", "establish a new credit relationship", "grant new facilities"

**Conclusions framing:** "grant", "initiate relationship", emphasis on projected returns.

**Recommendation support points:**
1. Company background and market position
2. Proposed facilities are project-related / self-liquidating
3. Secured by guarantee with guarantor NW
4. Projected profitability above benchmark
5. Market outlook / Vision 2030 alignment
6. Owner/shareholder commitment and net worth

### 7.3 Three Tiers of New Borrowers [PREFERRED]

**Tier 1 - Established companies with audited financials:** Most common. Have 2-3 years audited data but no ANB history. Financial analysis mirrors renewal style.

**Tier 2 - Early-stage/startup with limited financials:** Use explicit language: "The company is currently in the pre-operating phase", "company started operations in [date]". Shorter financial analysis, more emphasis on business plan and projections.

**Tier 3 - Newly formed SPVs with NO financials:** State explicitly: "The company recently established (in [year]) with no financial". Pivot entirely to projections, DSCR analysis, and owner net worth.

### 7.4 Re-initiation / Reinstatement Proposals [CONDITIONAL]

**[CONDITIONAL: when client previously had ANB facilities that were cancelled]**

A fourth proposal sub-type exists between New and Existing:
- Uses "New Borrower" template but with prior relationship context
- **Metadata:** "Borrower since: [YEAR]*" with asterisk footnote
- **Purpose:** Uses "re-initiate" / "re-establish" / "reinstate" instead of "initiate"
- **History section:** Explains prior cancellation reason and elapsed time
- **Key distinction:** Must reference prior conduct and reason for return

### 7.5 SPV / Fund Borrower Proposals [CONDITIONAL]

**[CONDITIONAL: when borrower is a CMA-regulated fund or special purpose vehicle]**

- Fund Details Table replaces standard ownership table
- Projected Cash Flow section with base case + moderate case scenarios
- Fund manager credentials section
- CMA regulatory references required
- Revenue = rental income or capital gains (not operating revenue)

### 7.6 Relationship Strategy [STRICT]

- **[STRICT]** New borrowers: Almost always "Grow"
- **[PREFERRED]** Existing borrowers: "Maintain", "Grow", "Improve", "Cut Back", or "Exit" based on situation

---

## 8. STYLE AND TONE RULES

### 8.1 Voice and Person [STRICT]

- **[STRICT]** Third person throughout. NEVER "I". Rarely "you".
- **[STRICT]** "We recommend" or "CBD recommends" for recommendations (active voice).
- **[PREFERRED]** Passive voice common in financial descriptions: "was reduced", "was recorded", "was increased"
- **[STRICT]** "Committee to note" for drawing attention to risks (formal device).

### 8.2 Overall Tone [STRICT]

- **[STRICT]** Formal-professional with occasional industry-standard informal touches ("cash rich", "bounce back")
- **[STRICT]** Objective and factual - every statement supported by numbers
- **[STRICT]** Cautiously optimistic - negative developments acknowledged but ALWAYS followed by mitigating factors
- **[STRICT]** Diplomatic - problems attributed to market conditions or external factors, NEVER to management failures
- **[STRICT]** Client claims always attributed: "as per the client", "as confirmed by CFO", "client informed us", "as per client's statement"

### 8.3 Negative Performance Handling [STRICT]

When a financial metric has deteriorated:
1. **[STRICT]** State the fact objectively with numbers
2. **[STRICT]** Attribute to external/market factors (not management)
3. **[STRICT]** Follow immediately with "However," or "Noting that," + mitigating factor
4. **[PREFERRED]** Reference collection confirmations, cost control efforts, or owner support
5. **[PREFERRED]** Use positive framing: "reduction in total exposure due to regular settlement" (positive spin on decrease)

### 8.4 "anb" Case Convention [PREFERRED]

- "anb" is frequently written in **lowercase** when referring to the bank in narrative text
- "ANB" in uppercase is also acceptable
- Both coexist within the same proposal

### 8.5 Typographical Conventions [PREFERRED]

These patterns are consistent across proposals and should be replicated:
- "comparing to" alongside "compared to" (both correct)
- "the client" (always lowercase "the" before "client")
- Missing prepositions in some constructions: "Leverage recorded in [year] X vs. X in [year]" (acceptable)
- Run-on bullet points (single dash with no line break between related items)
- "i.e." to provide actual amounts after percentages: "48% i.e. SR 94MM"

### 8.6 Section Naming Variations [PREFERRED]

The following naming variants are all acceptable (not perfectly standardized across analysts):

| Canonical Name | Acceptable Variants |
|----------------|-------------------|
| Financial summary | "Financial Summary", "Financial summery" |
| Justification / Rationale | "Justification/Rationale" |
| Conduct of Account | "Conduct of Account (Please tick if applicable & provide comments)" |
| Account strategy | "Account Strategy:", "Account strategy:" |
| Competition/Industry | "Competition / Industry" |
| Risk and Mitigation | "Risk & Mitigation" |
| Conclusions/Recommendations | "Conclusions / Recommendations" |

---

## 9. QUALITY CHECKLIST

Before finalizing any generated proposal, verify ALL of the following:

### Formatting Checks
- [ ] All narrative amounts use SR with MM/M/Bln suffix
- [ ] MM used for millions, M used for thousands (NOT reversed)
- [ ] All table values in thousands when header says SR'000
- [ ] SAR used ONLY in Account Profitability headers and Expected Loss
- [ ] All ratios use "x" suffix in narrative, plain decimals in tables
- [ ] All dates in dd/mm/yyyy format
- [ ] All losses in parentheses
- [ ] Percentages use % symbol, never "percent"
- [ ] Bullet points use hyphens, not asterisks or dots

### Structural Checks
- [ ] All 30 mandatory sections present in correct order
- [ ] Page header bars between major sections (doubled rows)
- [ ] Financial Highlights table has dual-panel layout
- [ ] All required table structures match specification
- [ ] Appendix #1 contains Company Background + History of Relationship
- [ ] Appendix #2 contains Income Statement + Balance Sheet + Capital Structure

### Financial Narrative Checks
- [ ] Income statement follows Revenue->COGS->OpEx->NP flow
- [ ] Transition phrase ("As a result of the above") before Net Profit
- [ ] NP paired with NPM in parentheses
- [ ] TNW and Leverage discussed together
- [ ] A/R discussion includes collection confirmation
- [ ] Auditor statement includes name, classification, and opinion type
- [ ] In-house analysis shorter than audited analysis

### Terminology Checks
- [ ] All terms exist in terminology bank
- [ ] No first person singular ("I")
- [ ] No emotional language
- [ ] No unqualified superlatives
- [ ] "said" used as demonstrative adjective where appropriate
- [ ] "to read/reach/record" used interchangeably

### Proposal Type Checks (New Borrower)
- [ ] Purpose says "initiate" not "renew"
- [ ] Existing row in Total Exposure = zeros/dashes
- [ ] Account Profitability Actual = dashes
- [ ] Customer Statistics = dashes
- [ ] Conduct of Account = "New relationship"
- [ ] Security dates = "TBO"
- [ ] Owner NW prominently featured

### Proposal Type Checks (Existing/Renewal)
- [ ] Purpose says "renew" with appropriate modifier
- [ ] Both Existing and Proposed rows populated
- [ ] Account Profitability has both Actual and Projected
- [ ] Customer Statistics populated
- [ ] History of Relationship is substantive narrative
- [ ] Conduct of Account populated with actual data

### Deviation Checks
- [ ] Every YoY financial change has a justification phrase
- [ ] TM/RAC deviations (if any) have formal justification language
- [ ] Auditor deviations (if any) include client commitment to change
- [ ] High leverage always followed by reclassification note or owner support
- [ ] Covenant breaches (if any) include breach fee and waiver language

### Tone Checks
- [ ] Negative developments followed by mitigating factors
- [ ] Client claims attributed ("as per client", "client confirmed")
- [ ] Diplomatic language (no management criticism)
- [ ] Cautiously optimistic overall tone
- [ ] External factors cited for poor performance

### Formatting Consistency Checks
- [ ] Leverage ratio "x" suffix used consistently in narrative (not tables)
- [ ] "vs." with period (not "vs" without) used consistently
- [ ] "SR" not "SAR" in all narrative text
- [ ] DOH expressed as "[X] days" in narrative
- [ ] DSCR expressed as plain decimal without "x" suffix

---

## 10. REFERENCE FILES

This master guardrails document was compiled from the following analysis files:

| File | Coverage | Size |
|------|----------|------|
| `01_terminology_bank.md` | 17 categories, 250+ approved terms across all proposal types | 475 lines |
| `02_phraseology_patterns.md` | 25 categories (A-Y) of sentence templates with placeholders | 1,166 lines |
| `03_financial_analysis_style_existing.md` | 25 dimensions (a-y) of financial writing style for renewals | 1,276 lines |
| `04_financial_analysis_style_new.md` | 19 dimensions (a-s) + 3 tiers + re-initiation sub-type | 1,139 lines |
| `05_structural_comparison.md` | 43+45 sections mapped, 21 table types, 9 approval patterns | 782 lines |
| `06_deviation_justification_bank.md` | 500+ justification phrases across 10 categories incl. TM/RAC | expanded |
| `07_formatting_standards.md` | 14 critical rules, 11 documented inconsistencies, pricing section | 831 lines |
| `wave1_terminology_analysis.md` | Foundation terminology with Wave 2 collection instructions | 764 lines |
| `wave1_financial_analysis.md` | Foundation financial patterns and deviation repository | 534 lines |

**Batch collection files (raw data from full corpus):**

| File | Coverage |
|------|----------|
| `batch_01_existing.md` through `batch_08_existing.md` | All ~100 existing/renewal proposals |
| `batch_09_new.md` through `batch_12_new.md` | All ~51 new borrower proposals |

**Total unique proposals analyzed: 150+**
**Total analysis output: 7,000+ lines across 10 thematic files + 12 batch files**

---

*Document version: 2.0 | Updated: 2026-02-18 | Source: ANB CBD Proposal Database | Wave 2 synthesis complete*
