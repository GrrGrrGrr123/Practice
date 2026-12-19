from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from sqlalchemy.exc import NoResultFound
from app.core.database import engine, Base, SessionLocal
from app.core.events import bus
from app.modules.users import models as um, router as ur
from app.modules.tickets import models as tm, router as tr
from app.modules.sla import models as sm, service as ss
from app.modules.notifications import models as nm, service as ns

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async def on_created(payload):
        async with SessionLocal() as db:
            await ss.SLAService(ss.SLARepo(db)).on_ticket_created(payload)
            await ns.NotificationService(db).log_notification(payload)

    async def on_status(payload):
        async with SessionLocal() as db:
            await ns.NotificationService(db).log_notification(payload)

    bus.subscribe("TicketCreatedEvent", on_created)
    bus.subscribe("TicketStatusChangedEvent", on_status)
    bus.subscribe("SLABreachedEvent", on_status)
    yield

app = FastAPI(title="ServiceDesk Core", lifespan=lifespan)

@app.exception_handler(RequestValidationError)
async def val_err(req: Request, exc: RequestValidationError):
    return JSONResponse(status_code=422, content={"detail": "Validation error"})

@app.exception_handler(NoResultFound)
@app.exception_handler(ValueError)
async def nf_err(req: Request, exc: Exception):
    return JSONResponse(status_code=404, content={"detail": "Not found"})

app.include_router(ur.router)
app.include_router(tr.router)