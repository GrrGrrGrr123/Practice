from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from .models import SLARecord

class SLARepo:
    def __init__(self, db: AsyncSession): self.db = db
    async def create(self, ticket_id: int, deadline_at):
        r = SLARecord(ticket_id=ticket_id, deadline_at=deadline_at)
        self.db.add(r); await self.db.commit(); await self.db.refresh(r); return r
    async def get_overdue(self, now):
        q = select(SLARecord).where(SLARecord.deadline_at < now, SLARecord.is_breached == False)
        return list((await self.db.execute(q)).scalars().all())