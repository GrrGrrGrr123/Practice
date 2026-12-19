from pydantic import BaseModel

class UserCreate(BaseModel):
    email: str
    password: str
    full_name: str
    role: str = "client"

class UserOut(BaseModel):
    id: int
    email: str
    full_name: str
    role: str

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"