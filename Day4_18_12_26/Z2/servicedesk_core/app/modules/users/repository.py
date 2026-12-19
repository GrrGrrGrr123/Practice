from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from .models import User

class UserRepo:
    def __init__(self, db: AsyncSession): self.db = db
    async def get_by_email(self, email: str):
        return (await self.db.execute(select(User).where(User.email == email))).scalar_one_or_none()
    async def get(self, uid: int):
        return await self.db.get(User, uid)
    async def create(self, **kwargs):
        u = User(**kwargs); self.db.add(u); await self.db.commit(); await self.db.refresh(u); return u