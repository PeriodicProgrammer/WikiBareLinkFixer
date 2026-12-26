import requests
from pubmed import *
from youtube import *
from general import *


def get_citation_data(url):
    fields = {}
    try:
        if is_pmc(url):
            fields = get_pmd(url)
        if is_youtube(url):
            fields = get_youtube(url)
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
    r"https://www.sciencedirect.com/science/article/pii/S0003267024006159?via%3Dihub"
))