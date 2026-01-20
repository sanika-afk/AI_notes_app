from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from database import SessionLocal

router = APIRouter()

class NoteCreate(BaseModel):
    title: str
    content: str

class AIService:
    def summarize(self, text: str):
        return "Short summary of the note"

    def generate(self, prompt: str):
        return "AI generated title"

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_ai_service():
    return AIService()

def get_current_user(db: Session = Depends(get_db)):
    # Placeholder for authentication logic - returns None for now
    return None

@router.post("/notes")
def create_note(note: NoteCreate, db: Session = Depends(get_db)):
    from models.note import Note
    user_id = 1  # Placeholder
    new_note = Note(**note.dict(), user_id=user_id)
    db.add(new_note)
    db.commit()
    db.refresh(new_note)
    return new_note


@router.post("/notes/{id}/summarize")
def summarize_note(
    id: int,
    db: Session = Depends(get_db)
):
    try:
        from models.note import Note
        note = db.query(Note).filter(Note.id == id).first()

        if not note:
            raise HTTPException(status_code=404, detail="Note not found")

        if not note.content:
            raise HTTPException(status_code=400, detail="Note has no content to summarize")

        ai = get_ai_service()
        summary = ai.summarize(note.content)

        return {"summary": summary}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error summarizing note: {str(e)}")


@router.post("/notes/{id}/suggest-title")
def suggest_title(
    id: int,
    db: Session = Depends(get_db)
):
    from models.note import Note
    note = db.query(Note).filter(Note.id == id).first()

    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

    ai = get_ai_service()
    title = ai.generate(f"Generate a title for: {note.content}")

    return {"title": title}
