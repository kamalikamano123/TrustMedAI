SEVERITY_WORDS = [
    "mild",
    "moderate",
    "severe",
    "terrible",
    "high",
    "low-grade"
]

DURATION_WORDS = [
    "one day",
    "two days",
    "three days",
    "one week",
    "two weeks",
    "one month"
]

SYMPTOM_EQUIVALENTS = {
    "chest pain": "chest discomfort",
    "fatigue": "tiredness",
    "stomach pain": "abdominal discomfort",
    "cough": "persistent cough"
}

import re


def extract_modification(original: str, counterfactual: str):

    # Severity change
    for word in SEVERITY_WORDS:
        if word in original.lower() and word not in counterfactual.lower():
            for new_word in SEVERITY_WORDS:
                if new_word in counterfactual.lower():
                    return f'Severity changed: "{word}" → "{new_word}"'

    # Duration change
    for word in DURATION_WORDS:
        if word in original.lower() and word not in counterfactual.lower():
            for new_word in DURATION_WORDS:
                if new_word in counterfactual.lower():
                    return f'Duration changed: "{word}" → "{new_word}"'

    # Symptom substitution
    for symptom, equivalent in SYMPTOM_EQUIVALENTS.items():

        if symptom in original.lower() and equivalent in counterfactual.lower():

            return f'Symptom substituted: "{symptom}" → "{equivalent}"'

    # Symptom removal
    original_words = set(re.findall(r"\w+", original.lower()))
    counter_words = set(re.findall(r"\w+", counterfactual.lower()))

    removed = original_words - counter_words

    if removed:
        return f"Removed: {', '.join(sorted(removed))}"

    # Symptom addition
    added = counter_words - original_words

    if added:
        return f"Added: {', '.join(sorted(added))}"

    return "Minor wording modification"