import re
class title:
    def __init__(self, val):
        self.val = val
    def __repr__(self):
        return f"Title: {self.val}"
class publisher:
    def __init__(self, val):
        self.val = val
    def __repr__(self):
        return f"Publisher: {self.val}"
class author_name:
    def __init__(self, first, last):
        self.first = first
        self.last = last
    def __repr__(self):
        return f"{self.last}, {self.first}"
class authors:
    def __init__(self, people):
        self.people = people
    def __repr__(self):
        return f"Authors: {self.people}"
class url:
    def __init__(self, val):
        self.val = val
    def __repr__(self):
        return f"URL: {self.val}"
class date:
    def __init__(self, val):
        if val is None:
            self.val = None
        elif re.fullmatch(r"\d{1,2}/\d{1,2}/\d+", val):
            self.val = val
        elif re.match(r"\d+-\d{1,2}-\d{1,2}T", val):
            self.val = val.split("T")[0]
        elif re.fullmatch(r"\d+-\d{1,2}-\d{1,2} \d{1,2}:\d{1,2}:\d{1,2}", val):
            self.val = val.split(" ")[0]
        else:
            self.val = val
    def __repr__(self):
        return f"date: {self.val}"
class lang:
    def __init__(self, code):
        if code is not None:
            code = code.lower()
        self.val = lang_codes.get(code, code)
    def __repr__(self):
        return f"Lang: {self.val}"
class doi:
    def __init__(self, val):
        self.val = val
    def __repr__(self):
        return f"doi: {self.val}"
lang_codes = {
    "fra": "fr",
    "eng": "en",
    "en-us": "en",
    "en-uk": "en",
    "en-gb": "en"

}
#print(date("2020-06-12T09:41:00+00:00"))