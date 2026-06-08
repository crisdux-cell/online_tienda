from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Mi Marketplace API"
    DATABASE_URL: str = "sqlite:///./tienda.db"
    SECRET_KEY: str = "supersecretkey"  # Esto debe cambiar en producción
    ALGORITHM: str = "HS256"

    class Config:
        env_file = ".env"

settings = Settings()