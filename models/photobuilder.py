
from app.models.BaseObj import BaseObject
from app.models.photo import Photo
from app.helpers.Content_helper import get_content

from enum import Flag, auto

class PhotoBuilder:
    def  __init__(self, photo_id, json):
        self.photo_id = photo_id
        self.json = json
        title = get_content(self.json, 'title')
        description = get_content(self.json, 'description')
        self.photo = Photo(photo_id, title, description)

    def build(self):
        return self.photo

    def with_tags(self):
        t = self.json['tags']
        tags = []
        for a in t['tag']:
            tags.append(a['raw'])
        self.photo.set_tags(tags)
        return self

    def with_dates(self):
        self.photo.set_dates(self.json['dates'])
        return self

    def with_link(self):
        u = self.json['urls']
        u = u['url']
        u = u[0]
        link = u['_content']
        self.photo.set_page(link)
        return self
