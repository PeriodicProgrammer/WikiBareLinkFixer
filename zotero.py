import requests
from urllib.parse import urlparse, quote
from config import HEADER


def get_zotero(url):
    parsed = urlparse(url)

    if parsed.scheme not in ("http", "https"):
        return None

    api_url = (
        "https://en.wikipedia.org/api/rest_v1/data/citation/zotero/"
        + quote(url, safe="")
    )

    try:
        response = requests.get(
            api_url,
            headers=HEADER,
            timeout=(5, 15)
        )

        response.raise_for_status()

        content = response.json()

    except (
        requests.RequestException,
        ValueError
    ) as e:
        return None
    return content
