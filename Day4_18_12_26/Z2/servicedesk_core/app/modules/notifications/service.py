from .models import NotificationLog
from sqlalchemy.ext.asyncio import AsyncSession

class NotificationService:
    def __init__(self, db: AsyncSession): self.db = db

    async def log_notification(self, payload: dict):
        msg = f"Ticket {payload['ticket_id']} event: {payload.get('status', 'SLA_BREACH')}"
        log = NotificationLog(recipient_id=payload.get("author_id", 1), message=msg, channel="console")
        self.db.add(log); await self.db.commit()
        print(f"[NOTIFICATION] {msg}")