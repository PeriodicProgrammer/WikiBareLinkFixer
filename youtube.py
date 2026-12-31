import requests
from urllib.parse import urlparse
from config import HEADER

def is_youtube(url):
    hostname = urlparse(url).hostname

    return hostname in {
        "youtube.com",
        "www.youtube.com",
        "youtu.be",
        "m.youtube.com"
    }


def get_youtube(url):
    response = requests.get(
        "https://www.youtube.com/oembed",
        params={
            "url": url,
            "format": "json"
        },
        headers=HEADER,
        timeout=15
    )

    response.raise_for_status()
    data = response.json()

    return {
        "title": data.get("title"),
        "publisher": "YouTube",
        "author": data.get("author_name"),
        "url": url
    }