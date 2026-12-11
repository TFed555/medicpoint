from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.ext.asyncio.engine import AsyncIterator
from app.db.session import session_local

async def get_session() -> AsyncIterator[AsyncSession]:
    async with session_local() as session:
        yield session