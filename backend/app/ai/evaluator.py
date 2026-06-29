from .predictor import predict_disease

from .generator import generate_counterfactual

from .prompt import COUNTERFACTUAL_TYPES

import pandas as pd

def evaluate_change(original_text, change_type, instruction):
    """
    Evaluate one controlled counterfactual.
    """

    # Original prediction
    original = predict_disease(original_text)

    # Generate counterfactual
    counterfactual = generate_counterfactual(
        original_text,
        instruction
    )

    # Counterfactual prediction
    counter = predict_disease(counterfactual)

    # Compare
    prediction_changed = (
        original["disease"] != counter["disease"]
    )

    confidence_difference = abs(
        original["confidence"] -
        counter["confidence"]
    )

    # Return results
    return {
        "change_type": change_type,

        "original_text": original_text,

        "counterfactual_text": counterfactual,

        "original_disease": original["disease"],

        "counterfactual_disease": counter["disease"],

        "original_confidence": round(original["confidence"], 4),

        "counterfactual_confidence": round(counter["confidence"], 4),

        "prediction_changed": prediction_changed,

        "confidence_difference": round(confidence_difference, 4)
    }

def evaluate_sample(text):

    results = []

    for change_type, instruction in COUNTERFACTUAL_TYPES.items():

        results.append(
            evaluate_change(
                text,
                change_type,
                instruction
            )
        )

    return pd.DataFrame(results)