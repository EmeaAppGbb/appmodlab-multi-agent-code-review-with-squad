from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://paystream:password@localhost:5432/paystream_db"
    REDIS_URL: str = "redis://localhost:6379"
    STRIPE_SECRET_KEY: str
    JWT_SECRET: str = "default_secret"  # ISSUE: Weak default secret
    WEBHOOK_SECRET: str = ""
    
    # ISSUE: No encryption key rotation
    ENCRYPTION_KEY: str = "fixed_encryption_key_1234567890abcdef"
    
    class Config:
        env_file = ".env"


settings = Settings()
