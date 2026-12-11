from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.api.dependencies import get_session
from sqlalchemy import text
from typing import Annotated
from fastapi import APIRouter, Depends
import asyncio
import logging

router = APIRouter()

@router.get("/health")
async def health(session: Annotated[AsyncSession, Depends(get_session)]) -> dict[str, str]:
    try:
        async with asyncio.timeout(3):
            await session.execute(text("SELECT 1"))
        return {"status":"ok", "db": "up"}
    except Exception as e:
        logging.error(e)
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database is unavailable",
        )
