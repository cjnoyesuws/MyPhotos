
from app.models.BaseObj import BaseObject

class Photoset:
    def __init__(self, photoset_id, title=None, description=None):
        super().__init__(photoset_id, title, description)
        self.photoset_id = photoset_id
        self.photo_count = -1
        self.photos = []
        self.cover_photo=None


    def photoset_id(self):
        return self.photoset_id


    def set_photoset_id(self, value):
        self.photoset_id = value

    def cover_photo(self):
        return self.cover_photo

    def set_cover_photo(self, value):
        self.cover_photo = value


    def photo_count(self):
        return self.photo_count

    def set_photo_count(self, value):
        self.photo_count = value

    def set_photos(self, photos):
        self.photos = photos

    def get_photos(self):
        return self.photos


    def add_photo(self, photo):
        self.photos.append(photo)


    def get_photo(self, index):
        if index < len(self.photos):
            return self.photos[index]
        else:
            return False
