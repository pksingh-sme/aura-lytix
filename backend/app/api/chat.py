from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app import schemas
from app.api import deps
from app.services.chat_service import ChatService

router = APIRouter()

@router.post("/", response_model=schemas.ChatResponse)
def chat(
    chat_request: schemas.ChatRequest,
    db: Session = Depends(deps.get_db),
    current_user: schemas.User = Depends(deps.get_current_active_user)
):
    """
    Chat with the AI assistant using RAG.
    """
    chat_service = ChatService(db)
    response = chat_service.chat(
        message=chat_request.message,
        user_id=current_user.id,
        context_files=chat_request.context_files,
        conversation_id=chat_request.conversation_id
    )
    return response

@router.get("/conversations", response_model=List[schemas.Conversation])
def get_conversations(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(deps.get_db),
    current_user: schemas.User = Depends(deps.get_current_active_user)
):
    """
    Get conversation history for the current user.
    """
    chat_service = ChatService(db)
    conversations = chat_service.get_conversations(
        user_id=current_user.id,
        skip=skip,
        limit=limit
    )
    return conversations

@router.get("/conversations/{conversation_id}", response_model=schemas.ConversationHistory)
def get_conversation_history(
    conversation_id: str,
    db: Session = Depends(deps.get_db),
    current_user: schemas.User = Depends(deps.get_current_active_user)
):
    """
    Get detailed conversation history.
    """
    chat_service = ChatService(db)
    history = chat_service.get_conversation_history(
        conversation_id=conversation_id,
        user_id=current_user.id
    )
    return history