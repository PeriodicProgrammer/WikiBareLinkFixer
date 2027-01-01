import requests
from urllib.parse import urlparse
from config import HEADER
import data as d


def is_archive(url):
    return is_internet_archive(url)


def get_archive(url):
    if is_internet_archive(url):
        return get_internet_archive(url)


def is_internet_archive(url):
    hostname = urlparse(url).hostname

    return hostname in {"www.archive.org", "archive.org"}


def get_internet_archive(url):
    split_url = url.split("/")
    id = None
    for i in range(1, len(split_url)):
        if split_url[i - 1] == "details":
            id = split_url[i]
            break
    if id is None:
        raise ValueError
    request = "https://archive.org/metadata/" + id
    response = requests.get(
        request, params={"format": "json"}, headers=HEADER, timeout=15
    )

    response.raise_for_status()
    data = response.json().get("metadata")
    fields = {
        "title": d.title(data.get("title")),
        "lang": d.lang(data.get("language")),
        "author": d.authors(data.get("creator")),
        "date": d.date(data.get("date")),
        "archive_url": d.url(url),
        "archive_date": d.date(data.get("addeddate")),
        "type": "archive",
    }
    if "page" in split_url:
        index = split_url.index("page")+1
        if index<len(split_url):
            fields["page"] = split_url[index]
    return fields


# print(get_internet_archive("https://archive.org/details/originofspecies00darwuoft/page/72/mode/2up?q=fries"))
