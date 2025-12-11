import threading
import sqlite3
import json
import os

from .factory import NoteFactory


class NoteManager:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls):
        if not cls._instance:
            with cls._lock:
                if not cls._instance:
                    cls._instance = super().__new__(cls)
                    cls._instance._init()
        return cls._instance

    def _init(self):
        self._notes = []
        # DB file placed in project root (parent of the notes package)
        base = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
        self._db_path = os.path.join(base, 'notes.db')
        self._conn = sqlite3.connect(self._db_path, check_same_thread=False)
        self._conn.row_factory = sqlite3.Row
        self._ensure_table()
        self._load_notes()

    def _ensure_table(self):
        cur = self._conn.cursor()
        cur.execute('''
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                type TEXT NOT NULL,
                title TEXT,
                content TEXT
            )
        ''')
        self._conn.commit()

    def _load_notes(self):
        cur = self._conn.cursor()
        cur.execute('SELECT id, type, title, content FROM notes ORDER BY id')
        rows = cur.fetchall()
        for r in rows:
            raw = r['content']
            try:
                parsed = json.loads(raw)
            except Exception:
                parsed = raw
            note = NoteFactory.create_note(r['type'], r['title'], parsed)
            note.id = r['id']
            self._notes.append(note)

    def add_note(self, note):
        cur = self._conn.cursor()
        content_str = json.dumps(note.content)
        cur.execute('INSERT INTO notes (type, title, content) VALUES (?,?,?)',
                    (note.__class__.__name__, note.title, content_str))
        self._conn.commit()
        note.id = cur.lastrowid
        self._notes.append(note)

    def list_notes(self):
        return list(self._notes)

    def get_note(self, note_id):
        for n in self._notes:
            if n.id == note_id:
                return n

        return None

    def update_note(self, note_id, title=None, content=None):
        """Update an existing note both in-memory and in the SQLite DB.

        - title: new title (string) or None to leave unchanged
        - content: new content; may be string, list or dict depending on note type
        Returns the updated Note object, or None if not found.
        """
        note = self.get_note(note_id)
        if not note:
            return None

        # Update in-memory note object according to type
        if title is not None:
            note.title = title

        if content is not None:
            # For TodoNote we accept comma-separated string or list
            try:
                note_type = note.__class__.__name__
            except Exception:
                note_type = None

            if note_type == 'TodoNote':
                if isinstance(content, str):
                    items = [t.strip() for t in content.split(',') if t.strip()]
                    note.content = items
                elif isinstance(content, list):
                    note.content = content
                else:
                    note.content = []
            else:
                # For other notes, allow storing lists/dicts or strings
                note.content = content

        # Persist changes to DB
        cur = self._conn.cursor()
        content_str = json.dumps(note.content)
        cur.execute('UPDATE notes SET title=?, content=? WHERE id=?',
                    (note.title, content_str, note_id))
        self._conn.commit()

        return note

    def delete_note(self, note_id):
        """Delete a note by id from memory and the DB. Returns True if deleted."""
        note = self.get_note(note_id)
        if not note:
            return False

        # remove from in-memory list
        self._notes = [n for n in self._notes if n.id != note_id]

        # remove from DB
        cur = self._conn.cursor()
        cur.execute('DELETE FROM notes WHERE id=?', (note_id,))
        self._conn.commit()
        return True
