
class PhotosetList:
    def __init__(self, page, pages, per_page, total):
        self.page = page
        self.pages = pages
        self.per_page = per_page
        self.total = total
        self.data = []

    def get_list_size(self):
        return len(self.data)

    def get_photosets(self):
        return self.data

    def get_photoset(self, ind):
        if ind < self.get_list_size():
            return self.data[ind]
        else:
            return False

    def add_photoset(self, photoset):
        self.data.append(photoset)



