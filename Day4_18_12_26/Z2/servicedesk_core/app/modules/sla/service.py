from datetime import datetime, timedelta, timezone
from .repository import SLARepo
from app.core.events import bus

DELAYS = {"high": 2, "medium": 8, "low": 24}

class SLAService:
    def __init__(self, repo: SLARepo): self.repo = repo

    async def on_ticket_created(self, payload: dict):
        hours = DELAYS.get(payload["priority"], 24)
        deadline = datetime.now(timezone.utc) + timedelta(hours=hours)
        await self.repo.create(payload["ticket_id"], deadline)

    async def check_breaches(self):
        overdue = await self.repo.get_overdue(datetime.now(timezone.utc))
        for rec in overdue:
            rec.is_breached = True
            await bus.publish("SLABreachedEvent", {"ticket_id": rec.ticket_id, "sla_id": rec.id})
        await self.repo.db.commit()