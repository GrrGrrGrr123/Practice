from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.modules.users.router import require_role, get_current_user
from .repository import TicketRepo
from .service import TicketService
from .schemas import TicketCreate, TicketOut, CommentCreate

router = APIRouter(prefix="/tickets", tags=["Tickets"])
def get_service(db: AsyncSession = Depends(get_db)): return TicketService(TicketRepo(db))

@router.post("", response_model=TicketOut)
async def create(data: TicketCreate, user=Depends(require_role("client", "admin")), svc=Depends(get_service)):
    return await svc.create(data, int(user["sub"]))

@router.get("", response_model=list[TicketOut])
async def list_tickets(status: str | None = None, priority: str | None = None, skip: int = 0, limit: int = 10, svc=Depends(get_service)):
    return await svc.repo.list(status, priority, skip, limit)

@router.patch("/{tid}/status", response_model=TicketOut)
async def change_status(tid: int, status: str, assignee_id: int | None = None, user=Depends(require_role("agent", "admin")), svc=Depends(get_service)):
    try: return await svc.change_status(tid, status, assignee_id)
    except ValueError: raise HTTPException(404, "Not found")

@router.post("/{tid}/comments")
async def add_comment(tid: int, data: CommentCreate, user=Depends(get_current_user), svc=Depends(get_service)):
    await svc.repo.add_comment(ticket_id=tid, author_id=int(user["sub"]), text=data.text)
    return {"ok": True}