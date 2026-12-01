
from app.models.BaseObj import BaseObject

class Photo(BaseObject):
    def __init__(self, photo_id, title=None, description=None):
        super().__init__(photo_id, title, description)
        self.photo_id = photo_id
        self.page = None
        self.height = -1
        self.width = -1
        self.tags = []
        self.dates = {}
        self.sizes = []

    def get_photo_id(self):
        return self.photo_id

    def set_photo_id(self, value):
        self.photo_id = value

    def get_dates(self):
        return self.dates

    def set_dates(self, dates):
        self.dates = dates

    def get_height(self):
        return self.height

    def set_height(self, height):
        self.height = height

    def get_tags(self):
        return self.tags

    def set_tags(self, tags):
        self.tags = tags

    def get_page(self):
        return self.page

    def set_page(self, page):
        self.page = page

    def get_sizes(self):
        return self.sizes

    def set_sizes(self, sizes):
        self.sizes = sizes



