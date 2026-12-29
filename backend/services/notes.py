from fastapi import APIRouter, status, Depends
from pydantic import BaseModel
from backend.database.connection import get_db
from backend.routers.auth import get_current_user

class Note(BaseModel):
    user: str
    header: str
    text: str


router = APIRouter()


@router.post("/new", status_code=status.HTTP_201_CREATED)
async def new_note(note: Note): #TODO: Refactor async db
    with get_db() as conn:
        conn.execute("""
        INSERT INTO notes (user, header, text) VALUES (?, ?, ?)
        """, (note.user_id, note.header, note.text))
    return {"status": "ok"}

@router.get("/all")
def get_notes(user: dict = Depends(get_current_user)):
    user_id = user["id"]

    with get_db() as conn:
        notes = conn.execute(
            """
            SELECT id, text
            FROM notes
            WHERE user = ?
            """,
            (user_id,)
        ).fetchall()

    return [dict(note) for note in notes]