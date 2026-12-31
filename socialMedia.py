import requests
import re
from urllib.parse import urlparse, unquote
from config import HEADER





SOCIAL_DOMAINS = {
    "bsky.app": "bluesky",
    "x.com": "twitter",
    "twitter.com": "twitter",
    "reddit.com": "reddit",
    "redd.it": "reddit",
    "instagram.com": "instagram",
    "facebook.com": "facebook",
    "tiktok.com": "tiktok",
    "threads.net": "threads"
}


def get_social_platform(url):
    hostname = (urlparse(url).hostname or "").lower()

    hostname = hostname.removeprefix("www.")
    hostname = hostname.removeprefix("m.")

    return SOCIAL_DOMAINS.get(hostname)


def is_social_media(url):
    return get_social_platform(url) is not None


# -------------------------
# BLUESKY
# -------------------------

def get_bluesky_metadata(url):
    API = "https://public.api.bsky.app/xrpc"
    parsed = urlparse(url)
    match = re.fullmatch(
        r"/profile/([^/]+)/post/([^/]+)/?",
        parsed.path
    )

    if not match:
        raise ValueError("Invalid Bluesky post URL")

    handle, post_id = match.groups()

    handle = unquote(handle)
    post_id = unquote(post_id)

    if handle.startswith("did:"):
        did = handle

    else:
        response = requests.get(
            f"{API}/com.atproto.identity.resolveHandle",
            params={"handle": handle},
            headers=HEADER,
            timeout=15
        )

        response.raise_for_status()
        did = response.json()["did"]

    at_uri = f"at://{did}/app.bsky.feed.post/{post_id}"

    response = requests.get(
        f"{API}/app.bsky.feed.getPostThread",
        params={
            "uri": at_uri,
            "depth": 0,
            "parentHeight": 0
        },
        headers=HEADER,
        timeout=15
    )

    response.raise_for_status()

    thread = response.json().get("thread", {})
    post = thread.get("post")

    if not post:
        raise ValueError("Bluesky post unavailable")

    record = post.get("record", {})
    author = post.get("author", {})

    published = record.get("createdAt")

    return {
        "title": record.get("text"),
        "publisher": "Bluesky",
        "author": (
            author.get("displayName")
            or author.get("handle")
        ),
        "username": author.get("handle"),
        "pub_date": published,
        "year": published[:4] if published else None,
        "lang": (
            record.get("langs", [None])[0]
            if record.get("langs")
            else None
        ),
        "url": url,
        "type": "social_media",
        "post_id": post_id
    }


# -------------------------
# MAIN SOCIAL MEDIA ROUTER
# -------------------------

def get_social_metadata(url):
    platform = get_social_platform(url)

    if platform == "bluesky":
        return get_bluesky_metadata(url)

    raise NotImplementedError(
        f"{platform} metadata retrieval is not implemented yet"
    )