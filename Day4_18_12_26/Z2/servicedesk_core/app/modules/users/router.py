import jwt
from fastapi import APIRouter, Depends, HTTPException, Header
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.core.config import settings
from .repository import UserRepo
from .service import UserService
from .schemas import UserCreate, UserOut, Token

router = APIRouter(prefix="/users", tags=["Users"])

def get_service(db: AsyncSession = Depends(get_db)):
    return UserService(UserRepo(db))

async def get_current_user(authorization: str = Header(...)):
    try:
        token = authorization.split()[1]
        return jwt.decode(token, settings.jwt_secret, algorithms=[settings.jwt_alg])
    except Exception:
        raise HTTPException(401, "Unauthorized")

def require_role(*roles):
    async def checker(user=Depends(get_current_user)):
        if user["role"] not in roles:
            raise HTTPException(403, "Forbidden")
        return user
    return checker

@router.post("/register", response_model=UserOut)
async def register(data: UserCreate, svc: UserService = Depends(get_service)):
    return await svc.register(data)

@router.post("/login", response_model=Token)
async def login(email: str, password: str, svc: UserService = Depends(get_service)):
    try:
        return {"access_token": await svc.authenticate(email, password)}
    except ValueError:
        raise HTTPException(401, "Bad credentials")