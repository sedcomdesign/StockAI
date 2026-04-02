from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = 'postgresql+psycopg2://inventory:inventory@db:5432/inventory'
    CORS_ORIGINS: str = 'http://localhost:5173'

settings = Settings()
