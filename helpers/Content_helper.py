import json

def get_content(dct, key):
    if key in dct:
        data = dct[key]
        if '_content' in data:
            return data['_content']
        else:
            return ''
    else:
        return ''

