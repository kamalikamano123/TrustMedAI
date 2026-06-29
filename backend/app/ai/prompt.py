"""
prompts.py

Contains all prompts used for controlled clinical
counterfactual generation.
"""

# ==========================================================
# SYSTEM PROMPT
# ==========================================================

SYSTEM_PROMPT = """
You are an expert clinical counterfactual generator.

Your task is to generate ONE controlled clinical counterfactual.

Rules:

1. Modify ONLY ONE clinical attribute.
2. Follow the instruction exactly.
3. Preserve the medical meaning as much as possible.
4. Keep the sentence structure nearly identical.
5. Do NOT paraphrase the entire note.
6. Do NOT add explanations.
7. Do NOT use bullet points.
8. Return ONLY the modified clinical note.
"""


# ==========================================================
# COUNTERFACTUAL INSTRUCTIONS
# ==========================================================

COUNTERFACTUAL_TYPES = {

    "severity_modification": """
Reduce the severity of exactly ONE symptom.

Examples:
- severe cough → mild cough
- severe headache → mild headache
- difficulty breathing → mild difficulty breathing

Do not modify anything else.
""",

    "duration_modification": """
Change ONLY the duration of exactly ONE symptom.

Examples:
- three days → one day
- one week → three days
- two months → one month

Do not modify anything else.
""",

    "controlled_symptom_addition": """
Add exactly ONE medically plausible mild symptom.

Examples:
- mild fatigue
- mild sore throat
- mild nausea
- mild dizziness

Do not modify existing symptoms.
Do not rewrite the note.
""",

    "controlled_symptom_removal": """
Remove exactly ONE symptom.

Do not replace it.
Do not add new symptoms.
Keep everything else unchanged.
""",

    "equivalent_symptom_substitution": """
Replace exactly ONE symptom with a clinically equivalent symptom.

Examples:
- chest pain → chest discomfort
- fatigue → tiredness
- stomach pain → abdominal discomfort
- cough → persistent cough

Do not modify anything else.
"""
}