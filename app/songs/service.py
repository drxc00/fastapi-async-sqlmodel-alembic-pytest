
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel import select
from .schema import Song, SongCreate

class SongService:
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def create(self, song: SongCreate) -> Song:
        new_song = Song(**song.model_dump())
        self.db.add(new_song)
        await self.db.commit()
        await self.db.refresh(new_song)
        return new_song

    async def get_all(self) -> list[Song]:
        query = select(Song)
        songs = await self.db.exec(query)
        return songs.all()
            