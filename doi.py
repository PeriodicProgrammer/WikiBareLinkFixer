import requests
import re
from urllib.parse import urlparse, unquote, quote


def get_doi(url):
    parsed = urlparse(url)

    if parsed.hostname not in {
        "doi.org",
        "dx.doi.org"
    }:
        return None

    doi = unquote(parsed.path.lstrip("/"))

    if not re.match(r"^10\.\d{4,9}/\S+$", doi):
        return None

    return doi


def is_doi(url):
    return get_doi(url) is not None


def get_crossref(url):
    doi = get_doi(url)

    if not doi:
        raise ValueError("Invalid DOI URL")

    api = (
        "https://api.crossref.org/works/"
        + quote(doi, safe="")
    )

    response = requests.get(
        api,
        headers={
            "User-Agent": (
                "WikiBareLinkFixer/0.1 "
                "(mailto:your-email@example.com)"
            )
        },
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

        year = parts[0]

        if len(parts) == 3:
            pub_date = f"{parts[0]:04d}-{parts[1]:02d}-{parts[2]:02d}"

        elif len(parts) == 2:
            pub_date = f"{parts[0]:04d}-{parts[1]:02d}"

        else:
            pub_date = str(parts[0])

    fields = {
        "title": (data.get("title") or [None])[0],
        "publisher": data.get("publisher"),
        "author": authors,
        "year": year,
        "pub_date": pub_date,
        "doi": data.get("DOI"),
        "journal": (
            data.get("container-title") or [None]
        )[0],
        "vol": data.get("volume"),
        "issue": data.get("issue"),
        "pages": data.get("page"),
        "url": url
    }

    return fields