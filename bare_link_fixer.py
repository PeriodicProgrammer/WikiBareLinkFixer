import requests

from pubmed import is_pmc, get_pmd
from youtube import is_youtube, get_youtube
from doi import is_doi, get_crossref
from socialMedia import is_social_media, get_social_metadata
from news import is_news, get_news
from archive import is_archive, get_archive
from general import get_web_metadata
from zotero import get_zotero


def get_citation_data(url):
    fields = None
    fields2 = None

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

        if not fields:
            fields = {"url": url, "error": "No metadata returned"}

    except requests.exceptions.HTTPError as error:
        status = error.response.status_code if error.response is not None else None

        fields = {
            "url": url,
            "error": (
                "Website blocks automated access"
                if status == 403
                else f"HTTP error: {status}"
            ),
        }

    except requests.exceptions.Timeout:
        fields = {"url": url, "error": "Request timed out"}

    except requests.exceptions.RequestException as error:
        fields = {"url": url, "error": str(error)}

    try:
        fields2 = get_zotero(url)

    except requests.exceptions.RequestException:
        fields2 = None

    return fields, fields2
