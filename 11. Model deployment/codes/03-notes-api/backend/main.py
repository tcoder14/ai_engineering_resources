from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Notes API")

# Side note: lets the web page (port 5500) call this API (port 8000).
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


# The shape of a note. FastAPI rejects requests that don't match it.
class Note(BaseModel):
    title: str
    content: str


# Our "database" for now: a dict in memory, {id: note}. Restarting the server empties it.
notes: dict[int, Note] = {}


@app.get("/")
def home():
    return {"message": "Hello, API!"}


@app.post("/notes", status_code=201)
def create_note(note: Note):
    note_id = max(notes, default=0) + 1
    notes[note_id] = note
    return {"id": note_id, **note.model_dump()}


@app.get("/notes")
def list_notes():
    return notes


@app.get("/notes/{note_id}")
def get_note(note_id: int):
    if note_id not in notes:
        raise HTTPException(status_code=404, detail="Note not found")
    return notes[note_id]


@app.put("/notes/{note_id}")
def update_note(note_id: int, note: Note):
    if note_id not in notes:
        raise HTTPException(status_code=404, detail="Note not found")
    notes[note_id] = note
    return note


@app.delete("/notes/{note_id}")
def delete_note(note_id: int):
    if note_id not in notes:
        raise HTTPException(status_code=404, detail="Note not found")
    del notes[note_id]
    return {"message": "Note deleted"}