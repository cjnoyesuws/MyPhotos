from app.models.flickrdb import database, User, Photo, PhotoTags, Collections
from app.models.flickrdb import CollSet, Photoset, Uicombo

def get_database():
    return database

class Flickrdb_Helper() :
    def __init__(self, db):
        self.db = db

    def get_user(self, user='christopher.j.noyes'):
        obj = User.get_or_none(user == user)
        return obj

    def get_photo(self, id):
        obj = Photo.get_or_none(id == id)
        return obj

    def get_photo_by_flickr(self, photoid):
        obj = Photo.get_or_none(photoid == photoid)
        return obj

    def flickr_photo_exists(self, photoid):
        obj = self.get_photo_by_flickr(photoid)
        if obj is None:
            return False
        else:
            return True


    def get_tags_photoid(self, photoid):
        obj = PhotoTags.get_or_none(flickr_photo_id=photoid)
        return obj

    def flickr_tags_exist(self, photoid):
        obj = self.get_tags_photoid(photoid)
        if obj is None:
            return False
        else:
            return True

    def add_photo(self, photoid, title, description, taken, saved):
        photo = Photo(photoid=photoid, title=title, description=description, taken=taken, saved=saved)
        rows = photo.save()
        data = {'rows': rows, "id": photo.id}
        return data

    def add_photo_tags(self, photoid, photo_id, tag1, tag2, tag3):
        tags = PhotoTags(flickr_photo_id=photoid, photo_id=photo_id, tag_1=tag1, tag_2=tag2, tag_3=tag3)
        rows = tags.save()
        data = {'rows': rows, "id": tags.id}
        return data

    def add_collection(self, key, title, description):
        coll = Collections(key=key, title=title, description=description)
        rows = coll.save()
        data = {'rows': rows, "id": coll.id}
        return data

    def add_collset(self, colection, title, description, set):
        cs = CollSet(colection, title, description, set)
        rows =cs.save()
        data = {'rows': rows, "id": cs.id}
        return data

