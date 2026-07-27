from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.config.security import get_current_user

from app.models.user import User

from app.schemas.chat_schema import (
    ChatRequest,
    ChatResponse,
    ChatHistoryResponse
)

from app.services.chat_service import ChatService


router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)

service = ChatService()


@router.post(
    "/",
    response_model=ChatResponse
)
def chat(
    request: ChatRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return service.ask(
        db=db,
        user_id=current_user.id,
        paper_id=request.paper_id,
        question=request.question
    )


@router.get(
    "/history/{paper_id}",
    response_model=list[ChatHistoryResponse]
)
def history(
    paper_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return service.history(
        db=db,
        user_id=current_user.id,
        paper_id=paper_id
    )


@router.get("/{chat_id}")
def get_chat(
    chat_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    chat = service.get_chat(
        db=db,
        user_id=current_user.id,
        chat_id=chat_id
    )

    if not chat:
        raise HTTPException(
            status_code=404,
            detail="Chat not found"
        )

    return {
        "id": chat.id,
        "paper_id": chat.paper_id,
        "question": chat.question,
        "answer": chat.answer,
        "citations": chat.citations,
        "created_at": chat.created_at
    }


@router.delete("/{chat_id}")
def delete_chat(
    chat_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    deleted = service.delete_chat(
        db=db,
        user_id=current_user.id,
        chat_id=chat_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Chat not found"
        )

    return {
        "message": "Chat deleted successfully."
    }


@router.delete("/paper/{paper_id}")
def clear_paper_chat(
    paper_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    service.clear_paper_chat(
        db=db,
        user_id=current_user.id,
        paper_id=paper_id
    )

    return {
        "message": "All chats deleted successfully."
    }