from datetime import datetime
from pydantic import BaseModel


class HistoryItemResponse(BaseModel):

    id: int
    prediction: str
    confidence: float
    created_at: datetime

    class Config:
        from_attributes = True


class HistoryDetailResponse(BaseModel):

    id: int
    symptoms: str
    prediction: str
    confidence: float
    summary: str

    analysis_json: dict
    counterfactuals_json: list

    created_at: datetime

    class Config:
        from_attributes = True