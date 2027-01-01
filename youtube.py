import requests

from urllib.parse import urlparse, parse_qs

from config import HEADER
import data as d

YOUTUBE_HOSTS = {
    "youtube.com",
    "www.youtube.com",
    "m.youtube.com",
    "youtu.be",
}


def get_video_id(url):
    """Extract a YouTube video ID from a URL."""

    parsed = urlparse(url)

    if parsed.scheme not in ("http", "https"):
        return None

    if parsed.hostname not in YOUTUBE_HOSTS:
        return None

    if parsed.hostname == "youtu.be":
        video_id = parsed.path.strip("/")

    elif parsed.path == "/watch":
        video_id = parse_qs(parsed.query).get("v", [None])[0]

    elif parsed.path.startswith("/shorts/"):
        video_id = parsed.path.split("/")[2]

    elif parsed.path.startswith("/live/"):
        video_id = parsed.path.split("/")[2]

    else:
        return None

    if not video_id:
        return None

    return video_id


def is_youtube(url):
    """Check whether the URL identifies a YouTube video."""

    return get_video_id(url) is not None


def get_youtube(url):
    """Retrieve YouTube video metadata using oEmbed."""

    if not is_youtube(url):
        return None

    response = requests.get(
        "https://www.youtube.com/oembed",
        params={
            "url": url,
            "format": "json",
        },
        headers=HEADER,
        timeout=(5, 15),
    )

    if response.status_code == 404:
        return None

    response.raise_for_status()

    data = response.json()

    if not isinstance(data, dict):
        return None

    return {
        "title": d.title(data.get("title")),
        "publisher": d.publisher("YouTube"),
        "author": d.authors(data.get("author_name")),
        "url": d.url(url),
        "type": "video",
    }
