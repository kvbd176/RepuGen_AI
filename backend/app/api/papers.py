from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.config.security import get_current_user
from app.database.database import get_db
from app.models.user import User
from app.schemas.paper_schema import PaperResponse
from app.services.paper_service import upload_paper
from app.services.paper_service import PaperService

router = APIRouter(prefix="/papers", tags=["Papers"])
service = PaperService()


@router.post("/upload", response_model=PaperResponse)
def upload(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    paper = upload_paper(db, file, current_user)

    if not paper:
        raise HTTPException(status_code=400, detail="Only PDF files are allowed.")

    return paper

@router.get("/")
def get_all_papers(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return service.get_all(
        db=db,
        user_id=current_user.id
    )

@router.get("/{paper_id}")
def get_paper(
    paper_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return service.get_by_id(
        db=db,
        user_id=current_user.id,
        paper_id=paper_id
    )

@router.delete("/{paper_id}")
def delete_paper(
    paper_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    success = service.delete(
        db=db,
        user_id=current_user.id,
        paper_id=paper_id
    )

    if not success:
        raise HTTPException(
            status_code=404,
            detail="Paper not found"
        )

    return {
        "message": "Paper deleted successfully"
    }