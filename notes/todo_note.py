from .note import Note

class TodoNote(Note):
    def __init__(self, title, todos):
        if isinstance(todos, str):
            items = [t.strip() for t in todos.split(',') if t.strip()]
        elif isinstance(todos, list):
            items = todos
        else:
            items = []
        super().__init__(title, items)

    def to_dict(self):
        return {
            'id': self.id,
            'type': self.type,
            'title': self.title,
            'todos': self.content,
        }
