from sqlalchemy.orm import Session

from app.database.models import Analysis


def save_analysis(
    db: Session,
    user_id: int,
    symptoms: str,
    prediction: dict
):
    """
    Save a prediction to the database.
    """

    # analysis = Analysis(
    #     user_id=user_id,
    #     symptoms=symptoms,
    #     prediction=prediction["prediction"]["disease"],
    #     confidence=prediction["prediction"]["confidence"],
    #     summary=prediction["summary"]
    # )
    analysis = Analysis(
    user_id=user_id,

    symptoms=symptoms,

    prediction=prediction["prediction"]["disease"],

    confidence=prediction["prediction"]["confidence"],

    summary=prediction.get("summary"),

    analysis_json=prediction.get("analysis"),

    counterfactuals_json=prediction.get("counterfactuals"),

    model_version="BioBERT v1"
)

    

    db.add(analysis)
    db.commit()
    db.refresh(analysis)

    return analysis