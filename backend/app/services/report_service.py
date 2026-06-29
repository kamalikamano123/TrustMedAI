import difflib
import pandas as pd


def extract_modification(original: str, counterfactual: str) -> str:
    """
    Extract the textual difference between the original
    and counterfactual symptom descriptions.
    """

    original_words = original.split()
    counter_words = counterfactual.split()

    diff = list(
        difflib.ndiff(original_words, counter_words)
    )

    removed = [
        word[2:]
        for word in diff
        if word.startswith("- ")
    ]

    added = [
        word[2:]
        for word in diff
        if word.startswith("+ ")
    ]

    if removed and not added:
        return f"Removed {' '.join(removed)}"

    if added and not removed:
        return f"Added {' '.join(added)}"

    if removed and added:
        return f"{' '.join(removed)} → {' '.join(added)}"

    return "No significant modification"


def analyze_counterfactuals(results: pd.DataFrame):
    """
    Analyze how stable the prediction is across
    counterfactual modifications.
    """

    prediction_changes = int(
        results["prediction_changed"].sum()
    )

    prediction_stable = prediction_changes == 0

    average_confidence_change = round(
        results["confidence_difference"].mean(),
        4
    )

    most_sensitive = results.loc[
        results["confidence_difference"].idxmax()
    ]

    least_sensitive = results.loc[
        results["confidence_difference"].idxmin()
    ]

    return {

        "prediction_stable": prediction_stable,

        "prediction_changes": prediction_changes,

        "average_confidence_change": average_confidence_change,

        "most_sensitive_change": {
            "type": most_sensitive["change_type"],
            "modification": extract_modification(
                most_sensitive["original_text"],
                most_sensitive["counterfactual_text"]
            ),
            "confidence_difference": float(
                most_sensitive["confidence_difference"]
            )
        },

        "least_sensitive_change": {
            "type": least_sensitive["change_type"],
            "modification": extract_modification(
                least_sensitive["original_text"],
                least_sensitive["counterfactual_text"]
            ),
            "confidence_difference": float(
                least_sensitive["confidence_difference"]
            )
        }

    }


def generate_summary(analysis):
    """
    Generate a human-readable explanation of the
    counterfactual analysis.
    """

    if analysis["prediction_stable"]:

        return (
            f"The predicted disease remained stable across all "
            f"controlled counterfactual modifications. "
            f"The largest confidence variation occurred after "
            f"{analysis['most_sensitive_change']['modification']} "
            f"({analysis['most_sensitive_change']['confidence_difference']:.4f}). "
            f"This indicates that the model is robust to small "
            f"clinically meaningful changes in the symptoms."
        )

    return (
        f"The prediction changed "
        f"{analysis['prediction_changes']} time(s) after "
        f"controlled counterfactual modifications. "
        f"The most influential modification was "
        f"{analysis['most_sensitive_change']['modification']}."
    )