"""Call OpenRouter API to generate Samir Odeh rationale using v7 skill rules."""
import json, os, sys, urllib.request

def read_file(path):
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()

# CLI args: <model_id> <temperature>
if len(sys.argv) < 3:
    print("Usage: python test_openrouter_v7.py <model_id> <temperature>")
    print("  e.g. python test_openrouter_v7.py google/gemini-3.1-pro-preview 0")
    sys.exit(1)

model = sys.argv[1]
temp = float(sys.argv[2])
temp_label = f"t{int(temp)}" if temp == int(temp) else f"t{temp}"

# Derive short name for output file
if "gemini" in model.lower():
    short_name = "gemini31pro"
elif "gpt" in model.lower():
    short_name = "gpt52"
else:
    short_name = model.replace("/", "_").replace("-", "")

SKILL_DIR = r"C:\Users\User\.claude\skills\anb-proposal-writing"

# Read skill and key reference files
skill = read_file(os.path.join(SKILL_DIR, "SKILL.md"))
examples = read_file(os.path.join(SKILL_DIR, "references", "08_rationale_examples.md"))
renewal = read_file(os.path.join(SKILL_DIR, "examples", "rat_renewal_clean.md"))

case_data = """
CASE DATA - Samir Odah Trading Co. (Renewal, Same Terms):
- Proposal type: Annual renewal, same terms and conditions, for another year
- Facilities: SR 10MM
- Company: Samir Odah Trading Co., one of the leading suppliers of automotive and machinery spare parts
- Divisions: 3 - automotive, industrial, drilling
- Key customers: ARAMCO, SABIC, all Cement companies, SAPTCO
- Sole agent for: FAG, INA Schaeffler, LUK, OSRAM
- Authorized distributor for: OPTIBELT, Rockell Automation (Dodge), VOITH TURBO
- Long-term contracts with: ARAMCO, SABIC, Cement factories, Packing Plants
- ARAMCO & SABIC require suppliers to maintain 6 months safety inventory level
- Dr. Samir Odeh: owner, 53 years of experience in the industry, involved in daily operations
- Mohammed Odeh: Managing Director, 27 years experience, involved in daily operations
- Mrs. Nesrin: co-guarantor
- ANB relationship since: 2010
- J&S Guarantee from: Dr. Samir Odeh, Mrs. Nesrin, Mr. Mohamed
- Guarantors estimated total NW: SR 120MM
- Current outstanding: SR 6.2MM of SR 10MM (62% utilization)
- Net sales 2024: SR 111.2MM (up from SR 106.2MM in 2023, +4.7%)
- NPM 2024: 1.8% (improved from 1.2% in 2023)
- Leverage: 75x
- Dues to owners: SR 93MM (no interest, no maturity date - reclassifiable as equity)
- Adjusted leverage after reclassification: 0.85x
"""

prompt = f"""You are writing a Justification / Rationale section for an ANB credit proposal.

FOLLOW THESE RULES EXACTLY - they are non-negotiable:

=== SKILL INSTRUCTIONS ===
{skill}

=== REFERENCE: Rationale Examples and Templates ===
{examples}

=== REFERENCE: Clean Renewal Example ===
{renewal}

=== CASE DATA ===
{case_data}

=== CRITICAL v7 RULES (ZERO TOLERANCE - VIOLATION = IMMEDIATE FAILURE) ===
- NEVER mention utilization figure (62%) anywhere - it is below 75%. Just write "Satisfactory handling of limits & commitment to settle obligations on time" with NO numbers, NO percentages
- NEVER use the word "thin" - use "low" instead (e.g. "NPM remains low" not "NPM remains thin")
- NEVER use "elevated" - use "high" or "still acceptable" instead
- NEVER use "specifically" - state the fact directly
- NEVER use "contractual" - use "long-term contracts with [clients]"
- NEVER use "inefficiency" - state the operational fact directly
- NEVER mention "management fee" in rationale - it belongs in Purpose section only
- NEVER use "principal-level accountability" - not ANB vocabulary
- NEVER use "disciplined drawdown" - not ANB vocabulary
- NEVER use "ensuring stable" or "ensuring continuous" or "ensuring availability" or "ensures stable" - state the fact directly
- NEVER use "defensible market position" - use "good market share" instead
- NEVER use "volume-based trading" - describe the business directly
- NEVER use "strong market position" - use "good market share" or "one of the major players"
- NEVER use "blue-chip" or "blue chip" - name the actual clients (ARAMCO, SABIC, etc.)
- NEVER use "diversified customer base" - list actual clients or say "broad client base"
- NEVER spell out "Net Profit Margin" - just use "NPM"
- NEVER include "Using anb-proposal-writing" in the output - that is a conversation message, not proposal text
- NEVER use "robust" in any context - not ANB vocabulary
- NEVER use "strategic" in any context - not ANB vocabulary

=== OUTPUT INSTRUCTIONS ===
Write ONLY the rationale text. No commentary, no explanations, no markdown code blocks, no headers like "Here is the rationale:".
Start directly with the purpose opening and end with "Based on the above, this proposal is recommended for approval."
"""

api_key = os.environ.get("OPENROUTER_API_KEY")
if not api_key:
    print("ERROR: OPENROUTER_API_KEY not set")
    sys.exit(1)

url = "https://openrouter.ai/api/v1/chat/completions"
payload = {
    "model": model,
    "messages": [{"role": "user", "content": prompt}],
    "temperature": temp,
    "max_tokens": 65536,
    "reasoning": {"effort": "high"}
}

data = json.dumps(payload).encode('utf-8')
req = urllib.request.Request(url, data=data, headers={
    "Content-Type": "application/json",
    "Authorization": f"Bearer {api_key}",
    "HTTP-Referer": "https://anb-proposal-testing.local",
    "X-Title": "ANB Proposal v7 Test"
})

print(f"Calling OpenRouter: model={model}, temperature={temp}, reasoning_effort=high")
try:
    resp = urllib.request.urlopen(req, timeout=300)
    result = json.loads(resp.read())

    # Debug: print full response structure keys
    choice = result["choices"][0]
    text = choice["message"]["content"]
    finish = choice.get("finish_reason", "N/A")
    usage = result.get("usage", {})

    print(f"Model: {result.get('model', model)}")
    print(f"Finish reason: {finish}")
    print(f"Prompt tokens: {usage.get('prompt_tokens', '?')}, Output tokens: {usage.get('completion_tokens', '?')}")
    if usage.get('total_tokens'):
        print(f"Total tokens: {usage['total_tokens']}")

except urllib.error.HTTPError as e:
    body = e.read().decode('utf-8', errors='replace')
    print(f"ERROR ({e.code}): {body[:500]}")
    sys.exit(1)
except Exception as e:
    print(f"ERROR: {e}")
    sys.exit(1)

# Clean up markdown code blocks if present
text = text.strip()
if text.startswith("```"):
    lines = text.split("\n")
    if lines[-1].strip() == "```":
        text = "\n".join(lines[1:-1]).strip()
    else:
        text = "\n".join(lines[1:]).strip()

OUT_DIR = r"C:\proposals_example\SODAS_full_package_example\proposals_database\analysis - v3\anb-proposal-writing-skill"
output_path = os.path.join(OUT_DIR, f"{short_name}_v7_{temp_label}_output.txt")
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(text + "\n")

print(f"\nOutput written to: {output_path}")
print(f"Word count: {len(text.split())}")
print(f"\n--- OUTPUT PREVIEW ---")
print(text[:500])
