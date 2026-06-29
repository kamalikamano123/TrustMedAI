from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.database.models import User

from app.auth.dependencies import get_current_user

from app.schemas.history import (
    HistoryItemResponse,
    HistoryDetailResponse
)

from app.services.history_service import (
    get_user_history,
    get_analysis_by_id
)

router = APIRouter(
    prefix="/history",
    tags=["History"]
)


@router.get(
    "/",
    response_model=list[HistoryItemResponse]
)
def history(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    return get_user_history(
        db,
        current_user.id
    )


@router.get(
    "/{analysis_id}",
    response_model=HistoryDetailResponse
)
def history_detail(
    analysis_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    analysis = get_analysis_by_id(
        db,
        analysis_id,
        current_user.id
    )

    if analysis is None:

        raise HTTPException(
            status_code=404,
            detail="Analysis not found"
        )

    return analysis