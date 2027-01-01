import requests
import re
from urllib.parse import urlparse, unquote, quote
from config import HEADER 
import data as d
import re
from urllib.parse import urlparse, unquote

DOI_PATTERN = re.compile(
    r"10\.\d{4,9}/[^\s?#]+",
    re.IGNORECASE
)

def get_doi(url):
    parsed = urlparse(url)
    if parsed.scheme not in {"http", "https"}:
        return None
    path = unquote(parsed.path)
    match = DOI_PATTERN.search(path)
    if not match:
        return None
    doi = match.group(0)
    return doi.rstrip(".,;")

def is_doi(url):
    return get_doi(url) is not None

def get_crossref(url):
    doi = get_doi(url)
    print(doi)
    if not doi:
        raise ValueError("Invalid DOI URL")
    api = (
        "https://api.crossref.org/works/"
        + quote(doi, safe="/")
    )
    response = requests.get(
        api,
        headers=HEADER,
        timeout=15
    )
    response.raise_for_status()
    data = response.json()["message"]
    authors = []
    for author in data.get("author", []):
        name = " ".join(
            filter(None, [
                author.get("given"),
                author.get("family")
            ])
        )
        if name:
            authors.append(name)
    published = data.get("published", {})
    date_parts = published.get("date-parts", [])
    year = None
    pub_date = None

    if date_parts and date_parts[0]:
        parts = date_parts[0]
        if len(parts) == 3:
            pub_date = f"{parts[0]:04d}-{parts[1]:02d}-{parts[2]:02d}"
        elif len(parts) == 2:
            pub_date = f"{parts[0]:04d}-{parts[1]:02d}"
        else:
            pub_date = str(parts[0])

    fields = {
        "title": d.title((data.get("title") or [None])[0]),
        "publisher": d.publisher(data.get("publisher")),
        "author": d.authors(authors),
        "pub_date": d.date(pub_date),
        "doi": d.doi(data.get("DOI")),
        "journal": (
            data.get("container-title") or [None]
        )[0],
        "vol": data.get("volume"),
        "issue": data.get("issue"),
        "pages": data.get("page"),
        "url": d.url(url),
        "type": "doi"
    }

    return fields
