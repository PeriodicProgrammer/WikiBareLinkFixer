import requests
from pubmed import *
from youtube import *
from doi import *
from googleBooks import *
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
        else:
            fields = get_web_metadata(url)
    except requests.exceptions.HTTPError as error:
        if error.response.status_code == 403:
            return {
                "url": url,
                "error": "Website blocks automated access"
            }
    return fields


print(get_citation_data(
    r"https://www.google.co.uk/books/edition/The_War_of_the_Worlds_Illustrated/AARbzgEACAAJ?hl=en"
))