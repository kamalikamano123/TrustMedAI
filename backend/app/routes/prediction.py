from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas.prediction import PredictionRequest

from app.database.database import get_db
from app.database.models import User

from app.auth.dependencies import get_current_user

from app.services.prediction_service import predict_with_counterfactuals
from app.services.analysis_service import save_analysis

router = APIRouter()


@router.post("/predict")
def predict(
    request: PredictionRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    result = predict_with_counterfactuals(
        request.symptoms
    )

    save_analysis(
        db=db,
        user_id=current_user.id,
        symptoms=request.symptoms,
        prediction_result=result
    )

    return result