import torch
from .loader import tokenizer
from .loader import model
from .loader import label_encoder
def predict_disease(text):
    """
    Predict disease and confidence for a clinical note.
    """

    inputs = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        padding=True,
        max_length=128
    )

    with torch.no_grad():
        outputs = model(**inputs)

    probabilities = torch.softmax(outputs.logits, dim=1)

    confidence, prediction = torch.max(probabilities, dim=1)

    disease = label_encoder.inverse_transform(
        [prediction.item()]
    )[0]

    return {
        "disease": disease,
        "confidence": confidence.item()
    }