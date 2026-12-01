from app.models.BaseObj import BaseObject
from app.models.photo import Photo
from app.models.photoset import Photoset
from app.helpers.Content_helper import get_content

class PhotosetBuilder:
    def __init__(self, photoset_id, json):
        self.photoset_id = photoset_id
        self.json = json
        title = get_content(self.json, 'title')
        description = get_content(self.json, 'description')
        self.photoset = Photoset(photoset_id, title, description)
        self.photoset.set_photo_count(json['count_photos'])

    def build(self):
        return self.photoset

    def add_photo(self, photo):
        self.photoset.add_photo(photo)

    def with_photos(self, photos):
        self.photoset.set_photos(photos)
        return self

    def with_cover(self, photo):
        self.photoset.set_cover_photo(photo)