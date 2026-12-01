
class BaseObject:
    def __init__(self, id_key, title, description=None):
        self.id_key = id_key,
        self.title = title
        self.description = description

    def get_id_key(self):
        return self.id_key

    def set_id_key(self, val):
        self.id_key = val

    def get_title(self):
        return self.title

    def set_title(self, val):
        self.title = val

    def get_description(self):
        return self.description

    def set_description(self, val):
        self.description = val

