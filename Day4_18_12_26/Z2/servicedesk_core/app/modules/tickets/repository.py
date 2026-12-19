from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from .models import Ticket, Comment

class TicketRepo:
    def __init__(self, db: AsyncSession): self.db = db
    async def create(self, **kwargs):
        t = Ticket(**kwargs); self.db.add(t); await self.db.commit(); await self.db.refresh(t); return t
    async def get(self, tid: int): return await self.db.get(Ticket, tid)
    async def list(self, status=None, priority=None, skip=0, limit=10):
        q = select(Ticket).offset(skip).limit(limit)
        if status: q = q.where(Ticket.status == status)
        if priority: q = q.where(Ticket.priority == priority)
        return list((await self.db.execute(q)).scalars().all())
    async def add_comment(self, **kwargs):
        c = Comment(**kwargs); self.db.add(c); await self.db.commit(); return c