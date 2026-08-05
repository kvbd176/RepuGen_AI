from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.config.security import get_current_user
from app.models.user import User

from app.services.workspace_service import WorkspaceService

router = APIRouter(
    prefix="/workspace",
    tags=["Workspace"]
)

service = WorkspaceService()


@router.get("/{paper_id}")
def get_workspace(
    paper_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return service.get_workspace(
        db=db,
        paper_id=paper_id
    )