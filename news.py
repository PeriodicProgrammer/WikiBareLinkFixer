import requests
from urllib.parse import urlparse

from config import HEADER
from API_keys import guardian_key

def is_news(url):
    return is_guardian(url)

def get_news(url):
    if is_guardian(url):
        return get_guardian(url)

def is_guardian(url):
    parsed = urlparse(url)

    return (
        parsed.scheme in {"http", "https"}
        and parsed.hostname in {
            "theguardian.com",
            "www.theguardian.com"
        }
    )


def get_guardian(url):
    if not is_guardian(url):
        return None

    parsed = urlparse(url)

    api_url = (
        "https://content.guardianapis.com"
        + parsed.path
    )

    response = requests.get(
        api_url,
        params={
            "api-key": guardian_key,
            "show-fields": "headline,byline"
        },
        headers=HEADER,
        timeout=15
    )

    response.raise_for_status()

    content = response.json()["response"]["content"]
    fields = content.get("fields", {})

    return {
        "title": fields.get("headline") or content.get("webTitle"),
        "publisher": "The Guardian",
        "author": fields.get("byline").split(" and "),
        "pub_date": content.get("webPublicationDate"),
        "url": url
    }
