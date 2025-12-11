from .text_note import TextNote
from .todo_note import TodoNote
from .academic_note import AcademicNote
from .hall_note import HallNote


class NoteFactory:
    @staticmethod
    def create_note(note_type, title, content):
        note_type = (note_type or 'TextNote')
        if note_type == 'TextNote':
            return TextNote(title, content)
        elif note_type == 'TodoNote':
            return TodoNote(title, content)
        elif note_type == 'AcademicNote':
            return AcademicNote(title, content)
        elif note_type == 'HallNote':
            return HallNote(title, content)
        else:
            return TextNote(title, content)
