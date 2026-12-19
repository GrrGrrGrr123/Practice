from datetime import datetime
from sqlalchemy import ForeignKey, DateTime, Boolean
from sqlalchemy.orm import Mapped, mapped_column
from app.core.database import Base

class SLARecord(Base):
    __tablename__ = "sla_records"
    id: Mapped[int] = mapped_column(primary_key=True)
    ticket_id: Mapped[int] = mapped_column(ForeignKey("tickets.id"))
    deadline_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    is_breached: Mapped[bool] = mapped_column(Boolean, default=False)