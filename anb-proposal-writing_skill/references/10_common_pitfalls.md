# Common Pitfalls, Mistakes, and Rationalizations

> Extracted from corpus analysis of 235 real ANB proposals. These patterns represent the most frequent errors LLMs make when generating ANB proposal text.

---

## Section-Specific Common Mistakes

| Mistake | Section | Why Wrong | Correct |
|---------|---------|-----------|---------|
| Metric walkthrough in Rationale | Rationale | Financial Analysis structure leaked into Rationale | Argumentative bullets organized by mitigant type |
| "We recommend" in Financial Analysis | Financial Analysis | Rationale language in wrong section | Descriptive metric narrative only |
| Organizing rationale by P&L sequence | Rationale | Mirrors Financial Analysis | Organize by: guarantee, collateral, backlog, conduct |
| SAR 71.2 million | Any | Wrong currency code + spelled-out scale | SR 71.2MM |
| Revenue grew from X to Y | Financial Analysis | Banned verb | Net sales increased to reach SR Y mainly due to... |
| shareholders' equity | Any | Wrong ANB term | owners' equity (or TNW) |
| a net loss of SR 1.8MM | Any | Wrong loss format | (SR 1.8MM) in parentheses |
| "durable competitive advantage" | Rationale | MBA language, not ANB | "good market share in their field" |
| "operational resilience" | Any | MBA language, not ANB | "acceptable financial performance" |
| **Bold headers** on bullets | Rationale | Not ANB formatting | Plain hyphen bullets, no bold |

---

## Same Data — Financial Analysis vs. Rationale

This worked example shows how the SAME financial data produces structurally DIFFERENT output depending on the section type.

**Scenario:** Revenue declined 25% to SR 38MM. Net loss of (SR 2.1MM). Leverage 5.8x. Guarantor NW SR 400MM. 100% collateral coverage.

### Financial Analysis version (metric walkthrough):

> Net sales decreased by 25% to record SR 38MM in 2024 compared to SR 51MM in 2023 mainly due to lower demand in the construction sector. COGS decreased to reach SR 29MM compared to SR 38MM. As a result of the above, the company recorded a net loss of (SR 2.1MM) vs. NP of SR 1.2MM in 2023 (NPM (5.5%) vs. 2.4%). TNW decreased to record SR 4.8MM compared to SR 6.9MM. Leverage ratio increased to 5.8x compared to 3.2x. However, noting that the limit is 100% covered by tangible security.

### Rationale version (approval argument):

> This proposal is to recommend renewal of the client's credit facilities for another year with same terms and conditions. Our recommendation is based on the following:
> - Satisfactory relationship since inception in 2015 with acceptable conduct of account
> - 100% covered by tangible security (title deeds valued SR 45MM)
> - High net worth of the guarantor Mr. [Name] with estimated NW of circa SR 400MM
> - J&S Personal guarantee from the owners
> - The client has a good market share in the automotive parts sector
>
> Committee to note, the company recorded a net loss of (SR 2.1MM) in 2024 and leverage increased to 5.8x. However, the facilities are fully covered by tangible security and supported by the personal guarantee of the HNWI guarantor.
>
> Based on the above, this proposal is recommended for approval.

**If your rationale looks like the Financial Analysis version above, you are writing the WRONG section type. Restructure around ARGUMENTS, not METRICS.**

---

## Rationalization Table

These are excuses the model generates to skip reading reference files. None are valid.

| Excuse | Reality |
|--------|---------|
| "I already know the ANB rules" | The 500+ exact phrases cannot be memorized. Read the file. |
| "The inline rules cover this" | Inline = formatting. Files = phrasing, templates, judgment. |
| "It's just a quick draft" | Wrong style means a rewrite. Read the file first. |
| "The metric pattern is enough" | Increases yes. Decreases, losses, weak metrics need `06_deviation_justification_bank.md`. |
| "I'll do the rationale like financial analysis" | **Different section, different structure.** Read `references/08_rationale_examples.md`. |
| "This sounds more professional" | **ANB style is plain and repetitive by design.** Committee members scan for familiar patterns. Novel language is a red flag, not an improvement. Use the exact corpus phrases. |
