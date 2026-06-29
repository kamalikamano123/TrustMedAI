from backend.app.ai.predictor import predict_disease
from backend.app.ai.evaluator import evaluate_sample

sample = """
I've had a terrible cough,
chest pain,
difficulty breathing for three days.
"""

print(predict_disease(sample))

print(evaluate_sample(sample))