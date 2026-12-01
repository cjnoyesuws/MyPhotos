
class Config():

    def __init__(self):
        self.config = {'api_key': '3d41b7cb2388f639cf11fd2b72198640', 'secret': 'b53a0e97c789fad6',
                       'user': '202439912@N08', 'pathalias': 'cjnoyesuws',
                       'site_title': 'My Photos',
                       'nav1': 'Collections', 'nav1_url': '$fk/photos/$pa/collections', 'nav1_path': 'collections',
                       'nav2': 'Albums', 'nav2_url': '$fk/photos/$pa/albums', 'nav2_path': 'albums',
                       'nav3': 'Photos', 'nav3_url': '$fk/photos/$pa', 'nav3_path': 'photos',
                       'nav4': 'Groups', 'nav4_url': '$fk/groups', 'nav4_path': 'groups',
                       'nav5': 'Stats', 'nav5_url': '$fk/photos/$pa/stats', 'nav5_path': 'stats',
                       'nav6': 'User', 'nav6_url': '$fk/people/$pa', 'nav6_path': 'user',
                       'homeDir': '/Users/christophernoyes/Documents/MyPhotos', 'collectionsEnabled': True
                       }

    def get_config(self):
        return self.config

    def get(self, key, default=''):
        if key in self.config:
            return self.config[key]
        else:
            return default

    def set(self, key, value = ''):
        if key is None:
            raise ValueError("key is None")
        elif value is None:
            raise ValueError("value is None")
        else:
            self.config[key] = value
