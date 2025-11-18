from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class ChatMessage(BaseModel):
    role: str  # "user" or "assistant"
    content: str
    timestamp: datetime

class ChatSource(BaseModel):
    file_id: str
    excerpt: str

class ChatRequest(BaseModel):
    message: str
    context_files: Optional[List[str]] = None
    conversation_id: Optional[str] = None

class ChatResponse(BaseModel):
    response: str
    sources: Optional[List[ChatSource]] = None
    conversation_id: str

class Conversation(BaseModel):
    id: str
    title: str
    created_at: datetime
    updated_at: datetime

class ConversationHistory(BaseModel):
    id: str
    title: str
    messages: List[ChatMessage]