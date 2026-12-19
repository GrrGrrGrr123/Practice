from datetime import datetime
from pydantic import BaseModel

class TicketCreate(BaseModel):
    title: str
    description: str
    priority: str = "medium"

class TicketOut(TicketCreate):
    id: int
    status: str
    author_id: int
    assignee_id: int | None
    created_at: datetime

class CommentCreate(BaseModel):
    text: str