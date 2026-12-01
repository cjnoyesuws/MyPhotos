class SiteConfig:
    def __init__(self, data):
        self.data = data

    def username(self):
        return self.data['user']

    def pathalias(self):
        return self.data['pathalias']

    def _replace_variables(self, value):
        replaced = value.replace("$fk", "https://www.flickr.com", 1)
        replaced = replaced.replace("$pa", self.pathalias(),1)
        return replaced

    def site_title(self):
        return self.data['site_title']

    def nav1(self):
        return self.data['nav1']

    def nav2(self):
        return self.data['nav2']

    def nav3(self):
        return self.data['nav3']

    def nav4(self):
        return self.data['nav4']

    def nav5(self):
        return self.data['nav5']

    def nav1_url(self):
        return self._replace_variables(self.data['nav1_url'])

    def nav2_url(self):
        return self._replace_variables(self.data['nav2_url'])

    def nav3_url(self):
        return self._replace_variables(self.data['nav3_url'])

    def nav4_url(self):
        return self._replace_variables(self.data['nav4_url'])

    def nav5_url(self):
        return self._replace_variables(self.data['nav5_url'])