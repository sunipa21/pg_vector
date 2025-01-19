import logging
from pathlib import Path

from dotenv import load_dotenv
from pydantic.v1 import BaseSettings

logging.basicConfig(level=logging.INFO)
logging.getLogger('httpx').setLevel(logging.WARNING)

load_dotenv()


class Settings(BaseSettings):
    OPENAI_API_KEY: str

    project_root = Path(__file__).parent
    DOCUMENTS_PATH: str = str(project_root / "docs")

    DATABASE_SCHEMA: str = "postgresql+psycopg"
    DATABASE_HOST: str = "localhost"
    DATABASE_PORT: int = 5433
    DATABASE_USER: str = "postgres"
    DATABASE_PASSWORD: str = "password"
    DATABASE_NAME: str = "postgres"

    EMBEDDING_COLLECTION_NAME: str = "documents"

    @property
    def DATABASE_URI(self) -> str:
            return f"{self.DATABASE_SCHEMA}://{self.DATABASE_USER}:{self.DATABASE_PASSWORD}@{self.DATABASE_HOST}:{self.DATABASE_PORT}/{self.DATABASE_NAME}"


settings = Settings()