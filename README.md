# Simple Note Manager

Minimal notes app demonstrating Singleton and Factory Method patterns.

Features
- Create notes (TextNote, TodoNote)
- Central `NoteManager` singleton stores all notes
- `NoteFactory` creates different note types
- Simple Flask backend + tiny frontend that calls the API

Run (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Open http://localhost:5000 in your browser.

API
- `GET /api/notes` — list notes
- `POST /api/notes` — create note, JSON body: `{ "type": "TextNote|TodoNote", "title": "...", "content": "..." }`

Design
- `notes/manager.py` : Singleton `NoteManager`
- `notes/factory.py` : `NoteFactory` with `create_note`
- `notes/text_note.py`, `notes/todo_note.py`, `notes/note.py`

You can add new note types by adding a new Note subclass and extending `NoteFactory`.
