from peewee import *

database = SqliteDatabase('app/db/flickr.db')

class UnknownField(object):
    def __init__(self, *_, **__): pass

class BaseModel(Model):
    class Meta:
        database = database

class CollSet(BaseModel):
    colection = TextField(null=True)
    description = TextField(null=True)
    set = TextField(null=True)
    title = TextField(null=True)

    class Meta:
        table_name = 'coll_set'

class Collections(BaseModel):
    description = TextField(null=True)
    key = TextField(null=True)
    title = TextField(null=True)

    class Meta:
        table_name = 'collections'

class Photo(BaseModel):
    description = TextField(null=True)
    photoid = IntegerField(null=True)
    saved = IntegerField(null=True)
    taken = TextField(null=True)
    title = TextField(null=True)

    class Meta:
        table_name = 'photo'

class PhotoTags(BaseModel):
    flickr_photo_id = IntegerField(null=True)
    photo_id = IntegerField(null=True)
    tag_1 = TextField()
    tag_2 = TextField(null=True)
    tag_3 = TextField(null=True)

    class Meta:
        table_name = 'photo_tags'

class Photoset(BaseModel):
    cover_photo = IntegerField(null=True)
    description = TextField(null=True)
    name = TextField(null=True)
    photo_count = IntegerField(null=True)
    photoset_id = IntegerField(null=True)

    class Meta:
        table_name = 'photoset'

class SqliteSequence(BaseModel):
    name = BareField(null=True)
    seq = BareField(null=True)

    class Meta:
        table_name = 'sqlite_sequence'
        primary_key = False

class TagHashtagAssoc(BaseModel):
    hashtag = TextField(null=True)
    tag = TextField()

    class Meta:
        table_name = 'tag_hashtag_assoc'

class Uicombo(BaseModel):
    combo = TextField(null=True)
    key = TextField(null=True)
    value = TextField(null=True)

    class Meta:
        table_name = 'uicombo'

class User(BaseModel):
    nsid = TextField(null=True)
    pathalias = TextField(null=True)
    username = TextField(null=True)

    class Meta:
        table_name = 'user'

