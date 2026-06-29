from app.ai.predictor import predict_disease
from app.ai.evaluator import evaluate_sample

from app.services.report_service import (
    analyze_counterfactuals,
    generate_summary
)

def predict_with_counterfactuals(symptoms: str):

    prediction = predict_disease(symptoms)

    counterfactuals = evaluate_sample(symptoms)

    analysis = analyze_counterfactuals(counterfactuals)

    summary = generate_summary(analysis)

    return {

        "prediction": prediction,

        "counterfactuals":
            counterfactuals.to_dict(orient="records"),

        "analysis": analysis,

        "summary": summary

    }