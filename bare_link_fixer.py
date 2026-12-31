import requests
from pubmed import *
from youtube import *
from doi import *
from socialMedia import *
from news import *
from general import *


def get_citation_data(url):
    fields = {}
    try:
        if is_pmc(url):
            fields = get_pmd(url)
        elif is_youtube(url):
            fields = get_youtube(url)
        elif is_doi(url):
            fields = get_crossref(url)
        elif is_social_media(url):
            fields = get_social_metadata(url)
        elif is_news(url):
            fields = get_news(url)
        else:
            fields = get_web_metadata(url)
    except requests.exceptions.HTTPError as error:
        if error.response.status_code == 403:
            return {
                "url": url,
                "error": "Website blocks automated access"
            }
    return fields


