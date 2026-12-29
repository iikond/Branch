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

from pathlib import Path
from fastapi import HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "branch-frontend" / "dist"

if (FRONTEND_DIR / "assets").is_dir():
    app.mount("/assets", StaticFiles(directory=FRONTEND_DIR / "assets"), name="assets")

@app.get("/", include_in_schema=False)
async def serve_root():
    return FileResponse(FRONTEND_DIR / "index.html")

@app.get("/{full_path:path}", include_in_schema=False)
async def serve_spa(full_path: str):
    if full_path.startswith(("api/", "docs", "redoc", "openapi.json")):
        raise HTTPException(status_code=404, detail="Not Found")

    candidate = (FRONTEND_DIR / full_path).resolve()
    if candidate.is_relative_to(FRONTEND_DIR.resolve()) and candidate.is_file():
        return FileResponse(candidate)

    return FileResponse(FRONTEND_DIR / "index.html")
