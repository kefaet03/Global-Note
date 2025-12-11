class Note:
    def __init__(self, title, content):
        self.id = None
        self.title = title
        self.content = content
        self.type = self.__class__.__name__

    def to_dict(self):
        return {
            'id': self.id,
            'type': self.type,
            'title': self.title,
            'content': self.content,
        }
