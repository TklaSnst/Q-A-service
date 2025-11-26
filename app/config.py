from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = "postgresql://qa_user:qa_password@localhost:5432/qa_db"

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
