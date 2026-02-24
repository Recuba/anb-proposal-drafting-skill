# ANB Credit Proposal Formatting Standards

## Contents
- A) Number Formatting
- B) Percentage Formatting
- C) Date Formatting
- D) Table Structures
- E) Ratio Formatting
- F) Currency and Unit Conventions
- G) Financial Statement Source Citation
- H) Pricing and Interest Rate Formatting
- I) Special Formatting
- J) Summary of Critical Formatting Rules
- K) Formatting Inconsistencies Documented

---

Comprehensive formatting conventions extracted from 95+ Existing and 51 New ANB commercial banking credit proposals, enhanced with patterns from 10 batch analysis files (batch_01 through batch_12, covering proposals dated 2022–2025).

---

## A) NUMBER FORMATTING

### Currency Abbreviation: SR vs SAR

| Context | Convention | Examples |
|---------|-----------|----------|
| Narrative text amounts | **SR** (always) | "SR 60MM", "SR 5.5MM", "SR 667M" |
| Table headers (exposure/securities) | **SR'000** or **SR '000'** | "Amounts in SR'000'", "Amounts in SR '000'" |
| Account Profitability section headers | **SAR'000** or **SAR '000** | "amounts in SAR '000 unless otherwise indicated", "amounts in SAR'000 unless otherwise indicated" |
| Expected Loss Amount field | **SAR** | "Expected Loss Amount in SAR" |
| PD/LGD row | Sometimes **SAR** | "Expected Loss Amount in SAR" with value "68,717" |

**Rule**: SR is used in all narrative text. SAR appears only in specific table headers (Account Profitability section) and the Expected Loss field. Both conventions coexist within the same proposal.

### Magnitude Suffixes: MM vs M vs K vs Bln

| Suffix | Meaning | Usage Context | Examples |
|--------|---------|---------------|----------|
| **MM** | Millions (always) | Narrative text for amounts >= 1 million | "SR 14MM", "SR 60MM", "SR 350MM", "SR 5.5MM", "SR 13.1MM", "SR 0.5MM" (rare) |
| **M** | Thousands (always) | Narrative text for amounts < 1 million | "SR 667M", "SR 625M", "SR 130M", "SR 164M", "SR 100M", "SR 250M" |
| **K** | Thousands (rare) | Very rarely used | "SR 347k" (lowercase k, uncommon); "SR 94K" (uppercase K, also seen) |
| **Bln** | Billions | Very large figures | "SR 5 Bln", "SR 1Bln", "SR 1.3Bln" |
| Full numbers | Raw values | All table cells | "10,000", "14,000", "58,183" |

**Critical Rule**:
- **MM = millions** (e.g., SR 14MM = SR 14,000,000)
- **M = thousands** (e.g., SR 667M = SR 667,000)
- Tables show raw thousands when header says "Amounts in SR'000'" (so "10,000" in table = SR 10,000,000 actual)
- In narrative, MM/M suffix is ALWAYS used; raw comma-separated numbers are never used in narrative

**Additional amount formats observed across batches:**

| Format | Example | Context |
|--------|---------|---------|
| `SR [X]MM → SR [Y]MM` | "SR 40MM → SR 64MM" | Growth range in narrative |
| `SR [X]MM to SR [Y]MM` | "SR 21MM to SR 46MM" | Range expression (batch_05) |
| `SR [X,XXX]M` | "SR 1,037 M", "SR 3,743M" | Large thousands with comma, M suffix (batch_01, batch_06) |
| `SR [X] M` | "SR 576 M" | Space before M (rare variant, batch_01) |
| `GBP [X]M` | "GBP 575M", "GBP 805M" | Foreign currency for London-booked property loans (batch_04) |
| `USD [X]MM` | "USD 657MM" | Market size references in narrative |
| `"circa SR [X]MM"` | "estimated NW of circa SR 20MM" | Approximations (batch_07) |
| `(SR [X]MM)` | "(SR 1.5MM)" | Parenthetical negatives for losses or sub-limits |
| `SR [X] billion` | "SAR 35-40 Million" | Written-out form with full word (batch_05) |

**Note on "SR [X,XXX]M" format**: When thousands-range amounts require precision, some proposals use comma-separated values followed by M: "SR 37,658M" = SR 37.658 million. This is distinct from "SR 37.658MM".

### Decimal Places in Amounts

| Amount Range | Decimal Convention | Examples |
|-------------|-------------------|----------|
| >= 10MM | Zero or one decimal | "SR 60MM", "SR 14MM", "SR 59.8MM", "SR 13.1MM" |
| 1MM - 9.9MM | One decimal typical | "SR 3.4MM", "SR 2.2MM", "SR 5.5MM", "SR 1.4MM" |
| < 1MM (using M) | Whole number typical | "SR 667M", "SR 625M", "SR 130M", "SR 309M" |
| Large with precision | Up to one decimal | "SR 213.5MM", "SR 173.7MM", "SR 44.9MM" |
| High-precision facility amounts | Two decimals (rare) | "SR 343.27MM", "SR 31.87MM" (batch_02) |

### Comma Usage in Numbers

| Context | Convention | Examples |
|---------|-----------|----------|
| Table cells | Always use commas for thousands | "10,000", "58,183", "173,756", "2,587" |
| Narrative text | Use MM/M suffix instead | "SR 10MM" not "SR 10,000" |
| Raw amounts in tables | Standard comma-separated | "26,692,000" (rare; usually in SR'000 format) |
| Small table values | No commas below 1,000 | "6", "2", "739", "570" |

### "Amounts in SR'000" Header Usage

Multiple spacing/quoting variants are used interchangeably across proposals:

| Variant | Frequency | Example |
|---------|-----------|---------|
| `Amounts in SR'000'` | Most common | "Total Exposure(Amounts in SR'000')" |
| `Amounts in SR '000'` | Common | "Facilities as per SIMAH (Borrower) (Amounts in SR '000')" |
| `Amounts in SR'000` | Occasional | "Security/Collateral/Support/Documentation(Amounts in SR'000')" |
| `amounts in SAR '000 unless otherwise indicated` | Account Profitability sections | "Account Profitability(amounts in SAR'000 unless otherwise indicated)" |
| `(Amounts in SR '000')` | With parentheses | Used in inline section headers |
| `SR'000` or `(SR 000)` | Table column label variant | Seen in some new-client proposals (batch_09) |

**Parentheses rule**: This header is almost always enclosed in parentheses when appearing inline within a table header.

### Annualized Revenue Notation

When interim financials are presented, proposals use:

| Pattern | Example |
|---------|---------|
| `(SR [X]MM if annualized)` | "SR 91MM (SR 121MM if annualized)" |
| `SR [X]MM on annualized basis` | "18% reduction on annualized basis" |
| `if annualized it will reach SR [X]MM by end of [year]` | "if annualized it will reach SR 213.4MM by end of 2024" |
| `SR [X]MM (i.e. SR [Y]MM on annualized basis)` | "SR 387MM (i.e. SR 516MM on annualized basis) for 9 months" |

---

## B) PERCENTAGE FORMATTING

### Decimal Places in Percentages

| Context | Convention | Examples |
|---------|-----------|----------|
| Financial ratios in narrative | One decimal typical | "48.5%", "50.5%", "5.7%", "42.7%" |
| Whole-number percentages | No decimal | "48%", "46%", "52%", "54%", "100%" |
| Margin percentages | One decimal when precise | "4.4%", "1.1%", "27%", "30%" |
| Growth percentages | Whole or one decimal | "12%", "22%", "13%" |
| SIMAH utilization % in tables | Whole numbers | "57", "86", "60" (no % sign in table cells) |
| PD percentages | Two or four decimal places | "0.50%", "0.87%", "2.64%", "0.5000%" |
| LGD percentages | Two decimal places typical | "59.99%", "66.92%", "60.71%"; whole number variant: "26%", "82%" |
| Return on RWA (RORWA) | Two decimal places | "3.70%", "7.60%", "23.11%", "18.34%" |
| Ownership percentages | Whole or one decimal | "43", "18", "29", "23.8%" |
| Coverage ratio | Integer | "119%", "150%", "200%" |
| Kafalah coverage | Integer | "75%", "80%" |
| CAGR | One decimal | "CAGR of 4% from 2023-2026" |
| Balance sheet % of total assets | Integer in parentheses | "(representing 14% of total assets)", "(constituting 10% of assets)" |

### % Symbol vs "percent"

- **Always use %** symbol - the word "percent" is never used in proposals
- In SIMAH table cells, the % symbol is omitted (bare numbers like "57", "86")
- In profitability table cells, sometimes shown as "100%" in Total rows but bare numbers elsewhere

**INCONSISTENCY NOTED**: One proposal (Hashemiyah batch_02) uses inverted format `%81` (percentage sign before number) — this appears to be a data-entry artifact; all other proposals use the standard `[number]%` format.

### How Percentage Changes Are Expressed

| Pattern | Usage | Examples |
|---------|-------|----------|
| "X%" direct statement | Most common for margins | "GPM slightly decreased to read 52%", "COGS margin increased to read 48%" |
| "by X%" for changes | Growth/decline amounts | "grew by 22%", "posted a 12% growth" |
| Parenthetical format | Dual amount/percentage | "5.7% (SR 3.4MM)", "4.4% (SR 12MM)", "2% (SR 3MM)" |
| "from X% to Y%" | Year-over-year comparison | "from 27% in 2022 to 30% in 2023" |
| "X% vs. Y%" | Alternative comparison | "52% in 2023 vs. 54% in 2022" |
| "increased by X% to reach SR YMM" | Full growth sentence | "increased by 85% to reach SR 266MM" |
| "decreased by X% to stand at SR YMM" | Full decline sentence | "decreased by 38% to reach SR 370MM in 2023 vs. SR 596MM in 2022" |
| "to record X% (SR YMM)" | Percentage then amount | "increased to record 12.3% (SR 132.1MM) in 2023" |
| "SR XMM (X%)" | Amount then bare percentage | "net profit of SR 44MM (18%) in 2023" |
| "NPM: X%" | NPM labeled in parentheses | "SR 20MM (NPM:5.6%)" |
| "[X]% NPM" | NPM abbreviated inline | "SR 46MM (18% NPM)", "SR 2.5MM (0.6% NPM)" |
| "NPM of [X]%" | Full NPM phrase | "NPM of 7%", "NPM of 17.7%" |
| "(i.e., NPM X%)" | NPM with "i.e." | "SR 3.3MM (i.e., NPM 2.7%)" |

### Net Loss Percentage Formatting

| Pattern | Examples |
|---------|---------|
| `(X%)` in parentheses | "net loss of SR 15MM (32%)" — parenthetical NLM |
| `NLM X%` | "NLM 2.9%" — Net Loss Margin label (batch_08) |
| `(NPM: -X%)` | Negative NPM notation |
| `gross loss margin of (18%)` | Parenthetical for gross loss percentage |

### Negative / Loss Values

- Negative percentages use parentheses: `(20.8%)`, `(1.6%)`, `(18%)`
- Negative TNW uses parentheses: `(SR 5.9MM)`, `(SR 352.8MM)`
- Negative leverage expressed as: `(3.64x)` or `(15.89)` (batch_08)

---

## C) DATE FORMATTING

### Date Formats in Tables

| Context | Format | Examples |
|---------|--------|----------|
| Header row dates | **dd/mm/yyyy** | "17/09/2024", "07/03/2024", "31/05/2023" |
| SIMAH report dates | **dd-mm-yyyy** | "13-09-2023", "17-09-2024", "12-02-2024" |
| SIMAH dates (alternate) | **dd.mm.yyyy** | "25.04.2022", "12.02.2024", "24.08.2023" |
| Hijri dates | **dd/mm/yyyy H** | "30/04/1403 H", "14/04/1449 H", "28/5/1430H" |
| CR registration dates | Gregorian or Hijri | "2022-12-31" (ISO), "14/06/1437 H" |
| Execution dates | **dd-mm-yyyy** or **dd/mm/yyyy** | "03-10-2023", "12/12/2023", "30/11/23" |
| Financial period dates | **dd-mm-yyyy** | "30-06-2024", "01-08-2024" |

**Note**: Three date separators coexist: slash (/), hyphen (-), and period (.). The slash format is most common in header rows. Hyphens are common in SIMAH dates.

### Date Formatting in Narrative Text

| Context | Format | Examples |
|---------|--------|----------|
| Financial Year End reference | **FYE YYYY** or **year YYYY** | "FYE2020", "FYE 2023", "year 2023" |
| FYE in column headers | **FYE YYYY** | "FYE 2020", "FYE 2021", "FYE 2022" |
| FY abbreviation | **FY YYYY** or **FY YYYY** | "FY 2022", "FY2022" (with or without space) |
| Period references | **mm-yyyy** or **mm/yyyy** | "06-2024", "06/2024" |
| Partial-year in-house data | **m/yyyy** or **mm/yyyy** | "9/2023", "11/2023" (month/year, no day) |
| Partial year reference | **dd-mm-yyyy** | "as of 30-06-2024" |
| Year only | **YYYY** | "in 2023", "in 2022" |
| "In house FS analysis" date | **dd-mm-yyyy** | "as of 30-06-2024" |
| Interim as of date (narrative) | **Sept. dd, YYYY** | "as per interim figures of Sep. 30, 2024" |
| Maturity date | **DD/MM/YYYY** or **Month YYYY** | "31/12/2025", "June 2026" |
| Rating model date | **MM/DD/YYYY** | "12/31/2023" (rating model format, batch_05) |

### Fiscal Year End References

| Pattern | Examples |
|---------|----------|
| "Financial FYE 31/12" | Column header in financial summary table |
| "Financial FYE" | When FYE month varies |
| "FYE 13.12" | Hijri year end in financial highlights table header (batch_01) |
| "for year 2023" | Narrative |
| "for the years ended 2022" | Narrative |
| "FYE2020, FYE2021 and FYE2022" | Compressed format in detailed analysis |
| "audited financials for year 2023" | Narrative |
| "including the period from 20-01-2023 till 30-06-2023" | Partial year |
| "Financial FYE 31/03" | Non-December year end (batch_01 — BADAN) |
| "as of 31.12.20XX" | Full date with dots in financial reference |

### Asterisk Convention for Unaudited Financial Columns

An asterisk (`*`) is used in financial highlight table headers to mark draft, unaudited, or client-provided financial columns:

| Usage | Example |
|-------|---------|
| Asterisked column year | "Financial FYE 31/12 ... *2024" |
| Footnote label | "Final draft." or "Unaudited" |
| Source designation | "Client" or "In-House" in the Source row for that column |

**Rule**: The asterisk in the column header always corresponds to a footnote "Final draft." or "Unaudited" below the table (batch_04 observation).

---

## D) TABLE STRUCTURES

### Header Table (Page 1)

Always the first element. Uses grid/box format:

```
| Client/Group Name | [Company Name] | Ref No | [CBDC-YYYY-NNNN] | Date | dd/mm/yyyy |
```

Variants:
- "Client/GroupName" (no space) vs "Client/Group Name"
- "Ref No" (no period) in header vs "Ref No." in page headers
- Some New proposals use "Client Name" instead of "Client/Group Name"

**Full cover table fields** (standardized in 2024-2025 proposals):
- Client(s)/Group Name | Ref No | Date
- Proposal Type | CIF Number(s)
- Credit Authority (Level 3 or Level 4)
- Basis for Ex-Com Approval
- Related party (Yes/No) | Exposure to Politically Exposed Persons (Yes/No)
- Rescheduled Exposure / Restructured Exposure
- Number of rollovers / No. of Restructures
- A-Listed / U-Listed
- Existing RR / Proposed RR
- Borrower Externally Rated / Borrower since
- Current Annual Review Expiry Date / Next Annual Review Expiry Date
- Provision/Interest in suspense
- SIC Code - Description
- Deviation of TM/RAC (refer to annex) / Within Approved Industry Cap
- Relationship Strategy: Grow / Maintain / Improve / Cut Back / Exit (checkboxes)

### Relationship Strategy Checkbox Row

Fixed format: `Grow [checkbox] | Maintain [checkbox] | Improve [checkbox] | Cut Back [checkbox] | Exit [checkbox]`

Two checkbox styles observed:
- Legacy text style: `"Grow ☒ Maintain ☐ Improve ☐ Cut Back ☐ Exit ☐"`
- Plain text: `"Grow / Maintain / Improve / Cut Back / Exit"` with selected item marked

New borrowers consistently show "Grow" selected.

### Repeating Page Header

Appears at every page break:

```
| Client Name | [Company Name] | Ref No. | [Ref Number] | Date | dd/mm/yyyy |
```

- Always uses "Client Name" (not "Client/Group Name")
- Always uses "Ref No." (with period)
- Typically appears as a duplicate pair (two identical rows stacked)
- Some proposals use "Client/Group Name" consistently instead

### Total Exposure Table

```
| Total Exposure(Amounts in SR'000') |         |                   |                  |      |                |                   |
|                                    | General | Contract Specific | One-Off(LCs/LGs) | MTLs | Total Exposure | Tangible Security |
| Existing                           | X       | X                 | X                | X    | X              | X                 |
| Proposed                           | X       | X                 | X                | X    | X              | X                 |
```

- Column order is always: General, Contract Specific, One-Off(LCs/LGs), MTLs, Total Exposure, Tangible Security
- Some New proposals use "Tangible Portion" instead of "Tangible Security"
- Some newer proposals (2024-2025) add a "Total Current Outstanding" column: General | Contract Specific | One-Off (LCs/LGs) | MTTs/MTLs | Total Limits | Total Current Outstanding | Value of Tangible Security
- Row labels in newer templates: "Existing-Customer / Proposed-Customer / Proposed-Group" (three rows)

### Ownership Table

| Pattern | Example |
|---------|---------|
| Standard format | Columns: Ownership/Nationality-Previous \| % \| Ownership/Nationality-Current \| % |
| No-change notation | "No change" or "Same" used when ownership unchanged |
| Single-owner line | "[Name]/[Nationality] \| [X]%" |

### Financial Highlights Table

Always 4-column years with dual panels:

```
| Financial FYE 31/12  | YYYY  | YYYY  | YYYY  | YYYY    | Financial FYE 31/12 | YYYY  | YYYY  | YYYY  | YYYY  |
| Source of Financials | X     | X     | X     | X       | Source              | X     | X     | X     | X     |
| Net Sales            | X     | X     | X     | X       | Total Bank Debt     | X     | X     | X     | X     |
...
| Leverage (TL/TNW)    | X     | X     | X     | X       |
```

Left panel rows (Income Statement side):
- Net Sales
- Net Operating Profit
- Other Income
- Interest Expenses
- Net Profit
- NPM (%) — sometimes appears as a distinct row
- EBITDA
- Receivables - DOH (or Receivables-DOH)
- Inventory - DOH
- Payables - DOH

Right panel rows (Balance Sheet side):
- Total Bank Debt
- Lease Obligations
- CPLTD including lease obligations
- Withdrawals (%of NP) or Withdrawals (% of NP)
- Total Investments
- Tangible Net Worth
- Leverage (TL/TNW) or Leverage(TL/TNW)
- Contingent Liabilities

**Auditor block** appears above the financial highlights table in newer proposals:
`Auditor Name: [Name] | Auditor Classification: [A2 / C / Not listed / Not rated]`

### Financial Covenants Table

Present in proposals with covenant conditions:

| Columns | Covenant | Based on financials dated | Current Level | Complied |
|---------|---------|--------------------------|---------------|----------|

Standard compliance note: `"(Complied as per audited FS FYE [YYYY])"`
Standard breach note: `"(not complied and covenant breach fee already collected)"`

### SIMAH Facilities Table

```
| Facilities                   | Date: dd-mm-yyyy | Date: dd-mm-yyyy |
| All Banks                    | ANB              | All Banks        | ANB   |
| Limit | Utiliz. | %         | Limit | Utiliz.  | %     | Limit | Utiliz. | % | Limit | Utiliz. | % |
| Direct                       | X     | X        | X     | X     | X       | X     | X     | X       | X |
| Indirect                     | X     | X        | X     | X     | X       | X     | X     | X       | X |
| Total                        | X     | X        | X     | X     | X       | X     | X     | X       | X |
```

Full SIMAH table structure (from batch_11 — detailed format):
- Header: "Facilities as per SIMAH (Borrower) [Company Name] (Amounts in SR '000')"
- Four date-columns in some proposals (two historical + two current dates)
- Each date split into All Banks / ANB sub-columns
- Sub-sub-columns: Limit / Utiliz. / %
- Rows: Direct / Indirect / Total
- Footer rows (outside main table): "Total Past Dues as per SIMAH Report: NA/[amount]" and "Aggregate no. of bounced checks: NA/[number]"
- Guarantor tables: "Facilities as per SIMAH (Guarantors) [Name]..."

**SIMAH Past Due Amount Formatting:**

| Format | Examples |
|--------|---------|
| Full SR amount with days | "SR 711,385 for 60 days. SR 294,945 for 120 days" |
| Abbreviated narrative | "SR 711.3M for 60 days" |
| Labeled | "PD amount of SR 443.7M for 60 days" |

**Note**: Decimal point used instead of comma in some SIMAH cells (e.g., "9.792" instead of "9,792") — apparent OCR/formatting artifact in scanned proposals.

### Account Profitability Table

**Current standard format (3 column groups):**

```
| Amounts in SR'000              | Last Year Projected | %   | Actual Profitability | % | Projected Profitability | % |
| Interest Income(Funded)        | X                    | X   | X                   | X | X                       | X |
| Trade Fees(LC/LG)              | X                    | X   | X                   | X | X                       | X |
| TBS/ANB Capital                | X                    | X   | X                   | X | X                       | X |
| Treasury income(FX)            | X                    | X   | X                   | X | X                       | X |
| Income from NIBs               | X                    | X   | X                   | X | X                       | X |
| Management fees                | X                    | X   | X                   | X | X                       | X |
| Total Gross Income             | X                    | X   | X                   | X | X                       | X |
| Return on RWA                  | X                    |     | X                   |   | X                       |   |
| Current Average utilization(%) | X                    |     |                     |   |                         |   |
| Ancillary business(if any)     | X                    |     |                     |   |                         |   |
```

- The three-group format (Last Year Projected / Actual / Projected) is the current standard (batch_11, batch_12)
- Earlier proposals used a two-group format (Actual / Projected)
- Row items may vary (e.g., "TBS/POS", "Mgmt.Fees&breach fee", "TBS/ANB Capital")
- For **new clients**: Last Year Projected and Actual columns show `"--"` throughout; only Projected is populated
- For new clients, "Current Average utilization(%):" shows `"New"` and "Ancillary business:" shows `"New"` or named cross-sell target

**Profitability amount format in this table:** Values stated in SR'000 (e.g., "1,321", "807"). Inline narrative references the total as "SR 309M" (using M suffix for thousands).

### Management Table

```
| Name | Age | Position | Education | Experience |
```

or

```
| Name | Position | Remarks / Qualification and Experience / Age |
```

or (batch_11 format):

```
| Name | Position | Age | Years of Experience | Nationality |
```

Column order varies by proposal. Experience shown as years (number only) or "X years". Guidance note in some proposals: "(focus on Key Management, Board Members, Management capability, stability, depth, breadth and succession planning)".

### Security Tables

Always two sections:
1. **TANGIBLE SECURITIES** - with DATE Executed, Date Evaluated, Value (Existing, Proposed)
2. **INTANGIBLE SECURITIES** - with Date Executed, VALUE (Existing, Proposed)

Note: "VALUE" is uppercase for intangible, "Value" is mixed case for tangible in some proposals.

**Tangible Securities columns** (full format):
`Facility No. | Full Description/Facility Coverage | Date Executed | Date Evaluated | Existing (Value) | Proposed (Value)`

**Intangible Securities standard entries:**
1. Facility Letter Agreement
2. Promissory Note
3. Guarantees

**Guarantee checkbox format** (appearing in intangible security section):
`☐ Personal ☐ Corporate ☐ Joint & Several ☐ Pro-Rata`

### Customer Statistics Table

Tracks:
- Columns: LC(S&D) | Export LC | Collection of Documents | Avalization | LG(BB,PB,ABG&Pay.B) | Other
- Rows: Recent / Previous — each showing: number / value / highest balance
- Plus: Credit turnover (Recent | Previous)
- Footer note: "Recent: from last annual review to current annual review. Previous: from the annual review before previous to last annual review."

### Fund / SPV Proposals — Additional Tables (2025 Template Addition)

For CMA-regulated real estate fund proposals (CBDC-2025-0625, CBDC-2025-0788 observed):
- **Fund details table**: Name | Fund Type | Fund Manager | Fund value | Board of Directors | Unit Holders | Fund objective | Fund tenor | Exit Strategy | Sector | Custodian | Auditor | Developer | Sources of funds
- **Land cost breakdown table**: Land Size (sqm) | Land Cost Rate | Land value | Land Vat | Commission | Commission Vat | Total land cost
- **Construction / use of funds table**
- **Projected Cash Flow table** (quarterly, multi-year)

### Empty/Nil Values in Tables

| Representation | Usage Context | Examples |
|---------------|---------------|----------|
| **-** (single dash) | Most common for empty/nil values | Used throughout SIMAH tables, financial tables |
| **--** (double dash) | Common alternative for nil | Used in financial tables, ownership; new-client historical columns |
| **---** (triple dash) | Occasionally for security tables | "Total Value --- ---" |
| **N/A** | "Not Applicable" | "Contingent Liabilities: N/A" |
| **NA** | Abbreviated N/A | "Basis for Ex-Com Approval: NA" |
| **NIL** or **Nil** | Explicit zero/none | "Cash Margin: Nil", "Provision: NIL" |
| **0** | Numeric zero | In financial cells, SIMAH cells |
| **(blank)** | Empty cell | In customer statistics tables |
| **TBO** | "To Be Obtained" | In new borrower security sections |
| **New** | New client fields | "Current Average utilization(%): New", "Ancillary business: New" |

**Rule**: Dashes (--, ---) and "NA/N/A" are used for truly empty/not-applicable fields. "Nil" is used specifically for zero-value financial items (especially Cash Margin). "0" is used for actual zero numeric values. "TBO" is used exclusively for new borrower securities not yet obtained. "New" appears in new-client profitability and statistics tables.

### Row Totals Display

- Always labeled "Total" or "total(Customer)" and "Grand Total(Group)"
- Total rows use the same formatting as data rows
- "100%" appears in Total Gross Income percentage column

---

## E) RATIO FORMATTING

### Ratio Display Conventions

| Ratio Type | Format | Examples |
|-----------|--------|----------|
| Leverage (TL/TNW) | Decimal with **x** suffix in narrative, plain decimal in tables | Table: "0.24", "1.67", "4.09" / Narrative: "0.24x", "1.11x", "1.66x" |
| Current Ratio | Decimal with **x** suffix | "0.76x", "0.58x", "1x" |
| Quick Ratio | Plain decimal | "1.24", "1.08", "0.80" |
| Debt-to-Equity | Plain decimal | "3.58", "2.86", "4.09" |
| DSCR | Plain decimal (no x suffix) | "1.80", "0.61", "1.15" |
| Return on RWA | Percentage | "3.70%", "7.60%", "23.11%" |
| PD | Percentage (two decimals) | "0.50%", "0.87%", "2.64%" |
| LGD | Percentage (two decimals typical) | "59.99%", "66.92%", "80.48%" |
| Covenant threshold | Plain decimal or ratio | "not to exceed 1.5" / "not to exceed 1:1" |

**Key Rule**:
- In **tables**, ratios are plain decimals WITHOUT the "x" suffix
- In **narrative text**, leverage and current ratios most commonly use the **x** suffix
- The **x** suffix is lowercase and attached directly to the number (no space): "0.24x" not "0.24 x"

### INCONSISTENCY: "x" Suffix on Leverage Ratios

**This is one of the most notable inconsistencies across the corpus:**

| Usage Pattern | Approximate Frequency | Examples |
|--------------|----------------------|---------|
| With "x" suffix | ~60% of narrative citations | "0.35x", "0.24x", "1.27x", "0.72x", "12x", "7x" |
| Without "x" suffix | ~40% of narrative citations | "0.68", "0.78", "1.37", "1.41", "1.02", "2.04" |
| Mixed within same document | Occasional | "2.04" then "2.08x" in same proposal (batch_06) |
| Integer leverage with "x" | For very high values | "12x", "7x", "586x" |
| Integer leverage without "x" | Also seen | "7" (Mejdaf, final comparison) |

**Conclusion**: The "x" suffix is conventional but not universal. Some writers consistently omit it. Both forms are acceptable; the proposal assembler should use "x" suffix as the target standard.

### Ratio References in Text

| Pattern | Examples |
|---------|----------|
| "leverage ratio improved to record 0.24x" | Direction + "to record" + value |
| "was: 1.66x in 2022" | Parenthetical with "(was:" pattern |
| "compared to 0.28x in 2022" | Comparison format |
| "leverage increased to 4x vs 2.86x in 2021" | Direct comparison with "vs" |
| "Leverage(TL/TNW)" | Table header format |
| "Leverage (TL/TNW)" | Alternative spacing |
| "[X]x in [year] vs. [Y]x in [year]" | Year comparison: "0.84x in 2023 vs. 0.27x in 2022" |
| "leverage improved to read [X]x" | "read" verb variant |
| "Leverage ratio stood at a healthy level of [X]x" | Qualitative descriptor |
| "Leverage ratio is ([X]x)" | Negative TNW parenthetical form |

### DOH (Days on Hand) Ratio Formatting

| Format | Examples |
|--------|---------|
| Plain integer in table | "83", "114", "138" (column labeled "Receivables-DOH") |
| "[X] days" in narrative | "101 days", "282 days" |
| "days receivable of [X] days" | "days receivable of 192 days" |
| "(was: [Y] days in [year])" | "101 days in 2023 (was: 92 days in 2022)" |
| "[X] days vs [Y] days in [year]" | "101 days vs 92 days in 2022" |
| "[X] days vs. [Y] days" | With period after "vs" (more formal) |
| "[X] days in [year] (was: [Y] days in [prior year])" | Full comparison format |

---

## F) CURRENCY AND UNIT CONVENTIONS

### SR'000 vs SR vs SAR

| Context | Currency Format | Examples |
|---------|----------------|----------|
| Table headers | **SR'000'** | "Total Exposure(Amounts in SR'000')" |
| Narrative amounts | **SR** + MM/M suffix | "SR 14MM", "SR 667M" |
| Account Profitability header | **SAR'000** or **SAR '000** | "amounts in SAR '000 unless otherwise indicated" |
| Expected Loss | **SAR** | "Expected Loss Amount in SAR: 68,717" |
| Profitability narrative | **SR** | "projected gross income of SR 309M" |

### Full vs Shortened Amounts

| Context | Convention |
|---------|-----------|
| Narrative text | ALWAYS shortened with MM/M: "SR 60MM", "SR 667M" |
| Financial summary tables | Full comma-separated in SR'000: "58,183", "2,587" |
| SIMAH tables | Full comma-separated in SR'000: "52,068", "29,699" |
| Purpose section | Shortened: "from SR 14MM to SR 13.1MM" |

### Foreign Currency References

- Foreign currencies are rarely mentioned
- Market size in USD: "USD 657MM in 2023" or "approximately USD 657MM"
- London-booked property loans use GBP: "GBP 575M", "GBP 805M" (batch_04 observation)
- Interest rate for GBP: "[X] months GBP CoF+[Y]% p.a." (batch_04)
- Generally, all amounts are in SAR/SR

---

## G) FINANCIAL STATEMENT SOURCE CITATION

### Audited vs Draft vs In-House

| Source Type | How Cited | Examples |
|------------|-----------|----------|
| Audited (SIMAH) | "Provided audited financials for year YYYY through SIMAH portal" | "through SIMAH portal audited by [Auditor Name] ([Classification])" |
| Audited (Tadawul) | "audited financial statements for year YYYY" | Source column shows "Tadawul" |
| In-House | "In house FS analysis as of dd-mm-yyyy" or "In-house" in source column | "In house figures", "In-House" |
| Draft | "Client" or "In-house" in source | "Source: Client" in financial table |
| Final Draft | Source column: "Client" with asterisk; footnote: "Final Draft." | Used for pre-audit financials |
| Unaudited | Asterisk (*) in column header; footnote: "Unaudited" | Marks client-provided/in-house columns |

### Auditor Citation Format

Standard pattern: "[Auditor Name] ([Classification]) who issued an [opinion type] opinion"

| Component | Examples |
|-----------|----------|
| Auditor Name | "Emad Al Maliki CPA", "Dr. Mohamed Al Amri & Co.", "RSM", "PWC", "BMB&CO" |
| Classification | "Not listed", "A1", "A2", "C listed", "not listed as per anb list", "not listed per ANB internal list", "Not classified as per ANB internal list", "classified C as per ANB internal list", "rated A2 as per ANB list" |
| Opinion | "unqualified opinion" (most common), "qualified opinion" |

Full example: "audited by Dr. Mohamed Al Amri & Co. (A2 auditor as per ANB's approved auditor's list) who rendered an unqualified opinion"

**Auditor classification variants observed** (batch_02, batch_05):
- `(A1 auditor as per ANB's approved auditor's list)`
- `(A1 class auditor as per ANB's approved auditor's list)`
- `(A2 as per ANB internal list)`
- `(classified A2 as per ANB internal list)`
- `(classified C as per ANB internal list)`
- `(C listed as per anb internal list)` — lowercase "anb" variant
- `(not listed as per ANB internal list)`
- `(Not classified as per ANB internal list)`
- `(not listed per ANB internal list)`

**New client mitigation phrase for unlisted auditors**: "We will recommend the client to change their auditor for next year."

### SIMAH Source Citation

- In SIMAH table headers: "Facilities as per SIMAH (Borrower) (Amounts in SR '000')"
- In narrative: "SIMAH report shows..."
- Source column: "SIMAH"
- Credit checking: "as per SIMAH report"

---

## H) PRICING AND INTEREST RATE FORMATTING

### Interest Rate Notation

| Format | Examples | Context |
|--------|---------|---------|
| `SIBOR+[X]% p.a.` | "SIBOR+2% p.a.", "SIBOR+3.5% p.a." | Standard SIBOR pricing |
| `SIBOR [tenor]+[X]%` | "SIBOR (3M)+3% p.a.", "SIBOR 6M + 2%", "SIBOR 1Y + 2% p.a." | SIBOR with tenor specified |
| `SAIBOR+[X]%` | "SAIBOR+4%", "SAIBOR+5%", "SAIBOR+4.5%" | SAIBOR-based pricing |
| `SAMA+[X]% p.a.` | "SAMA+1% p.a.", "SAMA+1.25% p.a.", "SAMA+0.75% p.a." | SAMA-based pricing |
| `SAMA+[X]%` | "SAMA+2%", "SAMA+0.50%" | Without p.a. |
| `SAMA Acceptance` | "SAMA Acceptance" | LG/LC acceptance rate |
| `[X] months GBP CoF+[Y]% p.a.` | "3 months GBP CoF+2.75% p.a." | London-booked facility |
| `No tariff` or `Nil` | "No tariff", "Nil" | Zero pricing |
| `Base-[X]%` | "Base-2%" | Base rate minus spread |

**Pricing entry format in facility table:**
- Existing column: states rate (e.g., "SIBOR+2% p.a.")
- Proposed column: "Same" when unchanged

### Cash Margin Notation

| Format | Examples |
|--------|---------|
| `CM: [X]%` | "CM: 5%", "CM: 10%" |
| `Nil CM` or `CM: Nil` | "Cash Margin: Nil" |
| `[X]% & CM: Nil` | Combined acceptance pricing and CM |

### Fee Notation

| Format | Examples |
|--------|---------|
| Management fee | "[X]% of [facility/limit]", "1% of the MTT limit", "0.25%", "0.5% of the facility limit" |
| Penalty/breach fee | "[X]% of total facilities/limits", "0.50%" |
| Issuance fee | "[X]%" |
| Deferred fee | "Deff Fee:[X]%" |
| Multi-part LC pricing | "Issuance: SAMA+[X]%|Deff Fee:[X]%|LCR:SIBOR+[X]%" |

### Tenor Formatting

| Format | Examples |
|--------|---------|
| Years | "1 year", "2.5 years", "5 years", "60 months" |
| Years with grace | "3 years (including 3 months grace period)" |
| Months | "9 months", "18 months", "270 days" |
| Months with deferral | "9 months including deferral and refinance period" |
| Installment count | "16 equal quarterly installments" |
| Quarterly with grace | "12 quarterly installments Starting after grace period" |

---

## I) SPECIAL FORMATTING

### Bold Usage Patterns

- Section headings use markdown ## for: "Account strategy", "Financial summary", "Justification / Rationale", "Competition/Industry", "Conclusions/Recommendations", "Appendix #1", etc.
- Within tables, no bold formatting is applied (plain text only)
- Risk table headers: "Description of Risks" and "Mitigating factors" (not bold, in table header)

### Bullet Point Conventions

| Symbol | Usage |
|--------|-------|
| **-** (hyphen) | Primary bullet point in all narrative sections |
| **1-, 2-, 3-** | Numbered items in purpose sections, facility listings |
| **1), 2)** | Numbered causes/reasons inline in narrative |
| None (plain text) | Some paragraphs in financial summary without bullets |

**Rule**: Almost all proposals use the hyphen (-) as the sole bullet character. Numbered lists use "1-", "2-", etc. or "1.", "2.", "3." format. Some proposals use "1)", "2)" for numbered inline causes (e.g., "mainly due to 1) reduction in financing facilities 2) growth in net worth"). Sub-bullets are rare; indentation is not used.

### Numbering Conventions

| Context | Format | Examples |
|---------|--------|----------|
| Facility numbering | "1.", "2.", "3." or "#1", "#2", "#3" | "facility #1", "limit No.1", "Facility No." |
| Purpose item numbering | "1-", "2-" (hyphen after number) | "1- Grant the client...", "2- Decrease limits..." |
| Appendix numbering | "#1", "#2", "# 1", "# 2" | "Appendix #1", "Appendix # 1", "Appendix # 2" |
| Section numbering | Arabic numerals | Rarely used in section headers |
| Inline cause numbering | "1)", "2)" | "mainly due to 1) reduction... 2) growth..." |

### Section Separator Conventions

- Page headers (Client Name table) serve as section separators
- The repeating `| Client Name | ... | Ref No. | ... | Date | ... |` block appears between major sections
- Usually duplicated (two identical rows stacked)
- No horizontal rules or blank dividers are used

### Standard Section Order (Existing Proposals)

1. Header Table (Credit Authority metadata)
2. Total Exposure Table
3. Purpose
4. Account Strategy
5. Ownership/Nature of Business/Legal Status
6. Financial Highlights Table (with Auditor info)
7. SIMAH Facilities Tables (Borrower, Owner, Guarantors)
8. Facilities with Other Banks
9. Facilities with ANB History
10. Group Summary Sheet
11. Affiliates/Subsidiaries
12. Facility Details Table
13. Security/Collateral Tables (Tangible + Intangible)
14. Account Profitability
15. Customer Statistics
16. Justification/Rationale
17. Financial Summary
18. Conduct of Account
19. Management
20. Competition/Industry
21. Risk and Mitigation
22. Conclusions/Recommendations
23. Recommendations/Approval of Business Unit
24. Comments/Recommendations/Approval of Credit Review
25. Appendix #1 (Company Background)
26. Appendix #2 (Detailed Financial Analysis)

### Standard Section Order (New Borrower Proposals — Extended)

New borrower proposals typically add sections between existing sections (batch_11 observation):

- (Between security and profitability) **Exceptions / Approval Conditions Table** — per facility, with Met/Not Met column
- (Between security and profitability) **Financial Covenants Table** — covenant / based on date / current level / complied
- (In appendix) Fund/SPV proposals add: Fund Details Table, Land Cost Breakdown, Projected Cash Flow Table

### Key Spacing and Typography Notes

1. **No space before parenthesis in many table headers**: "Total Exposure(Amounts in SR'000')" not "Total Exposure (Amounts in SR'000')"
2. **Mixed spacing in field labels**: "Leverage(TL/TNW)" and "Leverage (TL/TNW)" both appear
3. **Colon usage**: Section headers sometimes end with colon, sometimes not: "Purpose:" vs "Purpose"
4. **Period in Ref No.**: "Ref No." (with period) in repeating headers, "Ref No" (without) in first header
5. **Inconsistent parenthesis spacing**: "(SR 3.4MM)" with space, but "(25%)" without space before number
6. **"vs." vs "vs"**: Most proposals use "vs." with period; some omit the period ("vs SR 596MM"); no space before period: "0.78 vs.0.59" (MASHKATY variant)
7. **"p.a."**: Always used with annual interest rates, attached without space: "SIBOR+2% p.a." not "SIBOR+2% p. a."

### Checkbox Conventions

| Format | Usage |
|--------|-------|
| "[]" or "[ ]" | Conduct of Account checkboxes |
| "☐" / "☒" | Formal checkbox symbols in 2024-2025 proposals |
| Tick symbol or filled box | Not used in markdown conversion |
| Plain text listing | Items listed without checkboxes |

### Year-Over-Year Comparison Standard Phrases

| Pattern | Example |
|---------|---------|
| Primary pattern | "SR [X]MM in [YYYY] compared to SR [X]MM in [YYYY]" |
| "was:" pattern | "SR [X]MM in [YYYY] (was: SR [Y]MM in [YYYY])" |
| "vs." pattern | "SR [X]MM vs. SR [Y]MM in [YYYY]" |
| "vs" pattern (no period) | "SR [X]MM vs SR [Y]MM in [YYYY]" |
| Percentage first | "increased by [X]% to reach SR [X]MM in [YYYY] from SR [X]MM in [YYYY]" |
| "comparing to" | "SR 257MM ... comparing to SR 263MM in 2022" |
| "as compared to" | "SR [X]MM as compared to SR [Y]MM in [prior year]" |
| "from ... to" | "a growth in [item] from SR [X] to SR [Y]" |

### Project Completion / Time Elapsed Formatting

| Format | Examples |
|--------|---------|
| Completion percentage | "% of Completion: 36%", "70%", "13%", "100%" |
| Time elapsed percentage | "Time elapsed: 57%", "100%", "80%", "55%" |
| Compact format | "Comp.35% & elapsed time36%" (no space before %) |
| Contract value | "SR 77.5MM", "SR 397.2MM" |
| Backlog | "SR 454.3MM backlog" |

---

## J) SUMMARY OF CRITICAL FORMATTING RULES

1. **SR in narrative, SAR only in Account Profitability headers and Expected Loss field**
2. **MM = millions, M = thousands** (this is the most critical and potentially confusing convention)
3. **Tables always show raw numbers in SR'000** (i.e., thousands) - no MM/M suffix in tables
4. **Ratios use "x" suffix in narrative** - never in tables; approximately 60% of proposals use "x" suffix, 40% omit it — both are acceptable, "x" is preferred
5. **Dates use dd/mm/yyyy format** (day first, European style) - never mm/dd/yyyy
6. **Dashes (-, --) for empty values**, "NA"/"N/A" for not applicable, "Nil" for explicit zero
7. **Percentages always use % symbol** - never spell out "percent"
8. **Hyphens (-) for bullet points** - not asterisks, dots, or arrows
9. **Page headers repeat as doubled rows** at section breaks
10. **All financial table values are in thousands (SR'000)** unless header states otherwise
11. **Asterisk (*) in financial column headers** marks draft/unaudited years; accompanied by "Final draft." or "Unaudited" footnote
12. **Negative values and losses** use parentheses: "(SR 5.9MM)", "(20.8%)", "(3.64x)"
13. **Account Profitability table** now has three column groups: Last Year Projected / Actual / Projected (not just Actual / Projected)
14. **"x" suffix inconsistency** is a known corpus-wide pattern; writers apply it inconsistently — approximately 40% of leverage citations omit the "x" suffix even in narrative text

---

## K) FORMATTING INCONSISTENCIES DOCUMENTED

The following inconsistencies are observed across the proposal corpus and should be handled with tolerance in any automated parsing or assembly:

| Inconsistency | Description | Observed Range |
|--------------|-------------|----------------|
| "x" suffix on leverage | ~60% use "x", ~40% omit it | Both in 2022 and 2024 proposals |
| Space before MM | "SR 12.8 MM" vs "SR 12.8MM" | Rare; batch_06 example |
| "vs." vs "vs" | Period after vs varies | Throughout corpus |
| SR vs SAR in narrative | Overwhelming SR; rare SAR in narrative | Mostly 2022-2023 proposals |
| "Amounts in SR'000'" vs "(SR 000)" | Header label variants | Batch_09 vs earlier batches |
| Single vs double dash for nil | "-" vs "--" both used for empty | Throughout corpus |
| Leverage with vs without colon | "COGS: increased" vs "COGS increased" | Throughout corpus |
| NPM label variants | "NPM", "NPM:", "(NPM X%)", "(X% NPM)", "(i.e., NPM X%)" | Throughout corpus |
| Date separator | "/" vs "-" vs "." | Context-dependent but not always consistent |
| FYE label | "FYE YYYY" vs "FY YYYY" | Both appear; FYE more common |
| Inverted percentage | "%81" instead of "81%" | Single occurrence (Hashemiyah, batch_02); artifact |
| Decimal point instead of comma in SIMAH | "9.792" instead of "9,792" | OCR artifact in scanned proposals |
