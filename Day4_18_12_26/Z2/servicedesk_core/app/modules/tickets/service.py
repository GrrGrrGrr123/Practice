from datetime import datetime, timezone
from .repository import TicketRepo
from .schemas import TicketCreate
from app.core.events import bus

class TicketService:
    def __init__(self, repo: TicketRepo): self.repo = repo

    async def create(self, data: TicketCreate, author_id: int):
        t = await self.repo.create(**data.model_dump(), author_id=author_id)
        await bus.publish("TicketCreatedEvent", {"ticket_id": t.id, "priority": t.priority, "author_id": author_id})
        return t

    async def change_status(self, tid: int, status: str, assignee_id: int | None = None):
        t = await self.repo.get(tid)
        if not t: raise ValueError("Not found")
        t.status = status
        if assignee_id: t.assignee_id = assignee_id
        await self.repo.db.commit()
        await bus.publish("TicketStatusChangedEvent", {"ticket_id": t.id, "status": status, "author_id": t.author_id})
        return t