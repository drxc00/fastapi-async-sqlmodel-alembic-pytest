from fastapi import FastAPI
from .songs.route import router as songs_router

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to the Songs API"}

app.include_router(songs_router)