from fastapi.params import Depends
from sqlmodel.ext.asyncio.session import AsyncSession
from typing import Annotated
from .core.database import db

DBSession = Annotated[AsyncSession, Depends(db.session)]