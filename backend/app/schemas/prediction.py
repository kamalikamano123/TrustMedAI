from pydantic import BaseModel


class PredictionRequest(BaseModel):
    symptoms: str


class PredictionResponse(BaseModel):
    disease: str
    confidence: float
    counterfactuals: list
