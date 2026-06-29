from sqlalchemy.orm import Session

from app.database.models import Analysis


def get_user_history(
    db: Session,
    user_id: int
):

    return (
        db.query(Analysis)
        .filter(Analysis.user_id == user_id)
        .order_by(Analysis.created_at.desc())
        .all()
    )


def get_analysis_by_id(
    db: Session,
    analysis_id: int,
    user_id: int
):

    return (
        db.query(Analysis)
        .filter(
            Analysis.id == analysis_id,
            Analysis.user_id == user_id
        )
        .first()
    )