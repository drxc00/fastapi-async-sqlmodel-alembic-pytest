from fastapi import APIRouter

from app.deps import DBSession
from .schema import Song, SongCreate
from .service import SongService


router = APIRouter(prefix="/songs", tags=["songs"])


@router.post("/", response_model=Song)
async def create_song(song: SongCreate, db: DBSession):
    try:
        song = await SongService(db).create(song)
        return song
    except Exception as e:
        raise e


@router.get("/", response_model=list[Song])
async def get_all_songs(db: DBSession):
    try:
        songs = await SongService(db).get_all()
        return songs
    except Exception as e:
        raise e
