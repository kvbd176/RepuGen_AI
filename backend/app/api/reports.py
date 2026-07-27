from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.config.security import get_current_user
from app.database.database import get_db

from app.models.user import User

from app.schemas.report_schema import (
    ReportCreate,
    ReportResponse
)

from app.services.report_service import ReportService


router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)

service = ReportService()


@router.post(
    "/",
    response_model=ReportResponse
)
def create_report(
    request: ReportCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return service.create(
        db=db,
        user_id=current_user.id,
        paper_id=request.paper_id,
        report_type=request.report_type,
        title=request.title,
        content=request.content
    )


@router.get(
    "/",
    response_model=list[ReportResponse]
)
def get_reports(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return service.get_all(
        db=db,
        user_id=current_user.id
    )


@router.get(
    "/{report_id}",
    response_model=ReportResponse
)
def get_report(
    report_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    report = service.get_by_id(
        db=db,
        user_id=current_user.id,
        report_id=report_id
    )

    if not report:
        raise HTTPException(
            status_code=404,
            detail="Report not found"
        )

    return report


@router.delete(
    "/{report_id}"
)
def delete_report(
    report_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    deleted = service.delete(
        db=db,
        user_id=current_user.id,
        report_id=report_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Report not found"
        )

    return {
        "message": "Report deleted successfully."
    }