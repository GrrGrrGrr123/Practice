from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str = "sqlite+aiosqlite:///./servicedesk.db"
    jwt_secret: str = "secret"
    jwt_alg: str = "HS256"

settings = Settings()