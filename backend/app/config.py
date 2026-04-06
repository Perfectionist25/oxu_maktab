from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    server_port: int = 8081
    db_url: str = "postgresql://postgres:postgres@localhost:5432/osiyo_school"
    jwt_secret: str = "N2Q2N2Q5YzQ4YjZiN2M5YTQzZDM2NmU4MTM2NmU4ZmEyZmZmZmUxYmI2ZGRjNzRjM2Y4YjA4MmI2MWY4OA=="
    jwt_expiration_ms: int = 86400000
    upload_dir: str = "uploads"
    cors_allowed_origin_patterns: List[str] = ["http://localhost:*", "http://127.0.0.1:*"]

    class Config:
        env_file = ".env"

settings = Settings()