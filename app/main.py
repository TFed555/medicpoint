from fastapi import FastAPI
from sqlalchemy import text
from contextlib import asynccontextmanager
from sqlalchemy.exc import SQLAlchemyError
from app.db.session import engine
from app.api.routers import health


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        async with engine.begin() as conn:
            await conn.execute(text("SELECT 1"))
        app.state.db_ready = True
    except SQLAlchemyError:
        app.state.db_ready = False
    yield
    await engine.dispose()
    app.state.db_ready = False

app = FastAPI(title='MedicPoint', lifespan=lifespan)
app.include_router(health.router)


