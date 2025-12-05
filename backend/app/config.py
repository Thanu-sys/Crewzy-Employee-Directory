# backend/app/config.py
import os

class Settings:
    POSTGRES_DB = os.getenv("POSTGRES_DB", "crewzy")
    POSTGRES_USER = os.getenv("POSTGRES_USER", "crewzy_user")
    POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "crewzy_pass")
    POSTGRES_HOST = os.getenv("POSTGRES_HOST", "db")
    POSTGRES_PORT = os.getenv("POSTGRES_PORT", "5432")

    JWT_SECRET = os.getenv("JWT_SECRET", "change_me")
    JWT_ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))

settings = Settings()
