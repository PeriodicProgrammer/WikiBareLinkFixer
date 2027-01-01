import requests
from pubmed import *
from youtube import *
from doi import *
from socialMedia import *
from news import *
from archive import *
from general import *
from zotero import *
class data:
    def __init__(self, title, url, authors=None, pubDate=None):
        self.title = title
        self.url = url
        self.authors = authors
        self.pubDate = pubDate

def get_citation_data(url, attempt=0):
    fields = {}
    fields2 = get_zotero(url)
    try:
        if is_pmc(url):
            fields = get_pmd(url)
        elif is_archive(url):
            fields = get_archive(url)
        elif is_youtube(url):
            fields = get_youtube(url)
        elif is_social_media(url):
            fields = get_social_metadata(url)
        elif is_news(url):
            fields = get_news(url)
        elif is_doi(url):
            fields = get_crossref(url)
        else:
            fields = get_web_metadata(url)
        if fields == {}:
            raise Exception("No content returned")
    except requests.exceptions.HTTPError as error:
        if error.response.status_code == 403:
            return {
                "url": url,
                "error": "Website blocks automated access"
            }
        print(error.response.status_code)
        
    return (fields, fields2)
