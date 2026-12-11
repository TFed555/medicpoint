from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
import app.core.config as config


settings = config.get_settings()
db_url = settings.db_url
engine = create_async_engine(db_url, echo=settings.sql_echo, pool_pre_ping=True)

session_local = async_sessionmaker(engine, expire_on_commit=False)
