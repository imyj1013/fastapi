from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db

router = APIRouter(prefix="", tags=["chat"])


@router.get("/chat")
async def chat(db: Annotated[AsyncSession, Depends(get_db)]) -> dict[str, str]:
    # Keep DB dependency wired so request lifecycle includes session management.
    _ = db
    return {"message": "chat endpoint"}
