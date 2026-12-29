from fastapi import FastAPI
from .services import notes
from backend.routers import auth
from pathlib import Path
import backend.database.init_db as init_db

BASE_DIR = Path(__file__).resolve().parent
DB_DIR = BASE_DIR / "database" / "db.db"

init_db.init_db()
app = FastAPI()

app.include_router(auth.router, prefix="/api/auth", tags=["Auth"])
app.include_router(notes.router, prefix="/api/notes", tags=["Notes"])

@app.get("/api/test")
async def test():
    return {200:"OK"}