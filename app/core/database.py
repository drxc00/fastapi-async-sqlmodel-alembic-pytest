from sqlmodel import SQLModel
from .config import database_config
from pydantic import BaseModel
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlalchemy.ext.asyncio import create_async_engine, AsyncEngine
from typing import AsyncIterator
from sqlalchemy.orm import sessionmaker

class DBConfig(BaseModel):
    user: str
    password: str
    host: str
    port: int 
    name: str
    
    def url(self) -> str:
        # Asyncpg is the async driver for PostgreSQL
        return f"postgresql+asyncpg://{self.user}:{self.password}@{self.host}:{self.port}/{self.name}"

class DatabaseHandler:
    def __init__(self, config: DBConfig):
        self.config = config
        self.engine = create_async_engine(config.url())
        self.sessionmaker = sessionmaker(self.engine, expire_on_commit=False, class_=AsyncSession)
        
    async def session(self) -> AsyncIterator[AsyncSession]:
        """ The main interaction point with the database """
        async with self.sessionmaker() as session:
            yield session
        
    # Optional: Methods for initializing the tables
    # Preferably used for testing env
    # Migrations are handled by alembic
    async def create_all(self) -> None:
        async with self.engine.begin() as conn:
            await conn.run_sync(SQLModel.metadata.create_all)

    async def drop_all(self) -> None:
        async with self.engine.begin() as conn:
            await conn.run_sync(SQLModel.metadata.drop_all)
            
            
# Production database handler
config = DBConfig(**database_config)
db = DatabaseHandler(config)