from app.config import Config
import flickrapi
from app.models.photo import Photo
from app.models.photobuilder import PhotoBuilder
from app.models.photoset import Photoset
from app.models.photosetbuilder import PhotosetBuilder
from app.models.photosetlist import PhotosetList
from app.exceptions.exception import MyPhotoException

class FlickrBase:
    def __init__(self, config: Config):
        self.api_key = config.get('api_key', '')
        self.secret = config.get('secret', '')
        self.username = config.get('user', '')
        self.pathalias = config.get('pathalias', '')
        self.flickr = flickrapi.FlickrAPI(api_key=self.api_key, secret=self.secret,
                                          format='parsed-json')
        self.error_list = []

    def api_key(self):
        return self.api_key

    def secret(self):
        return self.secret

    def username(self):
        return self.username

    def pathalias(self):
        return self.pathalias

    def authenticate(self, auth_type='test', perms='read'):
        if auth_type == 'test':
            self.flickr.authenticate_for_test()
        elif auth_type == 'console':
            self.flickr.authenticate_console()
        elif auth_type == 'browser':
            self.flickr.authenticate_via_browser(perms)

    def get_captured_errors(self, reset=True):
        result = self.error_list
        if reset is True:
            self.error_list = []
        return result

    def reset_errors(self):
        self.error_list = []

    def add_error(self, error):
        self.error_list.append(error)

    def get_photo_json(self, photo_id):
        obj = {}
        try:
            obj = self.flickr.photos.getInfo(photo_id=photo_id)
        except MyPhotoException as e:
            self.add_error(e.get_message())
            return False
        return obj['photo']

    def get_photo_sizes(self, photo_id):
        sizes = {}
        try:
            sizes = self.flickr.photos.getSizes(photo_id=photo_id)
        except MyPhotoException as e:
            self.add_error(e.get_message())
            return False
        sizes = sizes['sizes']
        size = sizes['size']
        index = 0
        for index in range(len(size)):
            item = size[index]
            val = item['label']
            h = item['height']
            w = item['width']
            description = f"{val}-({h}x{w})"
            item['description'] = description
            size[index] = item
            index = index + 1
        return size

    def get_photo_list_flickr(self, id_list=None):
        data = []
        for val in id_list:
            photo = self.get_photo_flickr(photo_id=val)
            if photo is not False:
                data.append(photo)
        return data

    def get_photo_flickr(self, photo_id):
        json = self.get_photo_json(photo_id)
        if json is False:
            return False
        builder = PhotoBuilder(photo_id, json)
        builder = builder.with_tags().with_link().with_dates()
        return builder.build()

    def get_photoset_json(self, photoset_id):
        json = {}
        try:
            json = self.flickr.photosets.getInfo(photoset_id, self.username)
        except MyPhotoException as e:
            self.add_error(e.get_message())
            return False
        return json['photoset']

    def get_photoset_photos_json(self, photoset_id, page, per_page):
        json = {}
        try:
            json = self.flickr.photosets.getPhotos(photoset_id=photoset_id, page=page, per_page=per_page)
        except MyPhotoException as e:
            self.add_error(e)
            return False
        p = json['photoset']
        return p['photo']

    def get_photoset_flickr(self, photoset_id):
        json = self.get_photoset_json(photoset_id)
        if json is False:
            return False
        builder = PhotosetBuilder(photoset_id, json)
        count = json['count_photos']
        json = self.get_photoset_photos_json(photoset_id, 1, count)
        primary = json[0]
        primary = primary['id']
        for entry in json:
            if entry['isprimary'] == '1':
                primary = entry['id']
                break
        cover = self.get_photo_flickr(photo_id=primary)
        builder = builder.with_cover(cover)


    def get_photoset_list_page_json(self, page=1, per_page=10):
        result = {}
        try:
            result = self.flickr.photosets.getList(page=page, per_page=per_page)
        except MyPhotoException as e:
            self.add_error(e.get_message())
            return False
        json = result['photosets']
        return json


    def get_photoset_list_page(self, page=1, per_page=10):
        json = self.get_paged_photoset_list_json(page=page, per_page=per_page)
        if json is False:
            return json
        pages = json['pages']
        total = json['total']
        photosets = PhotosetList(page, pages,per_page, total)
        data = json['photoset']
        for entry in data:
            set = self.get_photoset_flickr(entry['id'])
            if set is not False:
                photosets.add_photoset(set)
        return photosets

