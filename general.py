import requests
import json
from bs4 import BeautifulSoup
from config import HEADER
import data as d

def get_web_metadata(url):
    response = requests.get(
        url,
        headers=HEADER,
        timeout=15
    )

    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    def get_meta(*names):
        for name in names:
            for attr in ("name", "property"):
                tag = soup.find("meta", attrs={attr: name})

                if tag and tag.get("content"):
                    return tag["content"].strip()

        return None

    def get_jsonld():
        for script in soup.find_all(
            "script",
            type="application/ld+json"
        ):
            try:
                data = json.loads(script.string or script.get_text())

                if isinstance(data, dict):
                    if "@graph" in data:
                        for item in data["@graph"]:
                            if isinstance(item, dict) and item.get(
                                "@type"
                            ) in ("Article", "NewsArticle", "BlogPosting"):
                                return item

                    return data

                if isinstance(data, list):
                    for item in data:
                        if isinstance(item, dict):
                            return item

            except (json.JSONDecodeError, TypeError):
                continue

        return {}

    jsonld = get_jsonld()

    fields = {}

    fields["title"] = d.title(
        get_meta(
            "og:title",
            "twitter:title",
            "title"
        )
        or jsonld.get("headline")
        or jsonld.get("name")
        or (
            soup.title.get_text(strip=True)
            if soup.title else None
        )
    )

    fields["publisher"] = d.publisher(
        get_meta(
            "og:site_name",
            "application-name"
        )
        or (
            jsonld.get("publisher", {}).get("name")
            if isinstance(jsonld.get("publisher"), dict)
            else None
        )
    )

    author = jsonld.get("author")

    if isinstance(author, dict):
        author = author.get("name")

    elif isinstance(author, list):
        author = [
            a.get("name") if isinstance(a, dict) else a
            for a in author
        ]

    fields["author"] = d.authors(
        get_meta(
            "author",
            "article:author",
            "twitter:creator"
        )
        or author
    )

    fields["pub_date"] = d.date(
        get_meta(
            "article:published_time",
            "datePublished",
            "date",
            "pubdate"
        )
        or jsonld.get("datePublished")
    )

    fields["lang"] = d.lang(
        soup.html.get("lang")
        if soup.html else None
    )

    fields["url"] = d.url(url)
    fields["type"] = "unknown"
    return fields