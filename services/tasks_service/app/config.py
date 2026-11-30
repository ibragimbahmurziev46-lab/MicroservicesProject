from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    db_host: str = "db"
    db_port: int = 5432
    db_name: str = "app"
    db_user: str = "postgres"
    db_password: str = "1234"

    @property
    def database_url(self) -> str:
        return f"postgresql+psycopg://{self.db_user}:{self.db_password}@{self.db_host}:{self.db_port}/{self.db_name}"

settings = Settings()