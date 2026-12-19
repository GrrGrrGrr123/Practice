import jwt, hashlib
from datetime import datetime, timedelta, timezone
from .repository import UserRepo
from .schemas import UserCreate
from app.core.config import settings

def _hash(p: str): return hashlib.sha256(p.encode()).hexdigest()

class UserService:
    def __init__(self, repo: UserRepo): self.repo = repo

    async def register(self, data: UserCreate):
        return await self.repo.create(
            email=data.email, hashed_password=_hash(data.password),
            full_name=data.full_name, role=data.role
        )

    async def authenticate(self, email: str, password: str) -> str:
        user = await self.repo.get_by_email(email)
        if not user or user.hashed_password != _hash(password):
            raise ValueError("Invalid credentials")
        payload = {"sub": str(user.id), "role": user.role, "exp": datetime.now(timezone.utc) + timedelta(hours=2)}
        return jwt.encode(payload, settings.jwt_secret, algorithm=settings.jwt_alg)

    async def get_user_by_id(self, user_id: int):
        return await self.repo.get(user_id)