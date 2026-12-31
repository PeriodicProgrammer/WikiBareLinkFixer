import requests
import re
from urllib.parse import urlparse
from config import HEADER
from urllib.parse import urlparse, unquote, quote
from API_keys import guardian_key

def is_news(url):
    return is_guardian()
def get_news(url):
    if is_guardian(url):
        return get_guardian(url)



def is_guardian(url):
    parsed = urlparse(url)
    if parsed.hostname not in {
        "www.theguardian.com"
    }:
        return False
    return True
def get_guardian(url):
    api = "content.guardianapis.com/"

    search = url.replace("www.theguardian.com/", api)
    response = requests.get(
        search,
        params={"api-key": guardian_key},
        headers=HEADER,
        timeout=15
    )
    response.raise_for_status()
    content = response.json()["response"]["content"]

    print(content)
    return {
        "pub_date": content.get("webPublicationDate"),
        "title": content.get("webTitle")
    }