import pytest
from unittest.mock import AsyncMock
from app.modules.users.service import UserService
from app.modules.users.schemas import UserCreate
from app.modules.tickets.service import TicketService
from app.modules.tickets.schemas import TicketCreate
from app.modules.sla.service import SLAService

@pytest.mark.asyncio
async def test_users_service():
    repo = AsyncMock()
    repo.create.return_value.id = 1
    svc = UserService(repo)
    u = await svc.register(UserCreate(email="a@b.com", password="p", full_name="A"))
    assert u.id == 1
    repo.create.assert_called_once()

@pytest.mark.asyncio
async def test_tickets_service(monkeypatch):
    repo = AsyncMock()
    repo.create.return_value.id = 1
    repo.create.return_value.priority = "high"
    repo.create.return_value.author_id = 1
    monkeypatch.setattr("app.core.events.bus.publish", AsyncMock())
    svc = TicketService(repo)
    t = await svc.create(TicketCreate(title="T", description="D", priority="high"), 1)
    assert t.id == 1

@pytest.mark.asyncio
async def test_sla_service():
    repo = AsyncMock()
    svc = SLAService(repo)
    await svc.on_ticket_created({"ticket_id": 1, "priority": "high"})
    repo.create.assert_called_once()