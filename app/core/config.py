from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy.engine import URL
from functools import lru_cache

class Settings(BaseSettings):
    model_config = SettingsConfigDict(extra='ignore', env_file='.env')
    app_env: str = Field(validation_alias='app_env')
    debug: bool
    db_user: str = Field(validation_alias='postgres_user')
    db_password: str = Field(validation_alias='postgres_password')
    db_name: str = Field(validation_alias='postgres_db')
    db_host: str = Field(validation_alias='postgres_host')
    db_port: int = Field(validation_alias='postgres_port')
    sql_echo: bool = False

    @property
    def db_url(self) -> URL:
        return URL.create(
            drivername="postgresql+asyncpg",
            username=self.db_user,
            password=self.db_password,
            host=self.db_host,
            port=self.db_port,
            database=self.db_name,
        )
    
@lru_cache
def get_settings():
    s = Settings()
    return s