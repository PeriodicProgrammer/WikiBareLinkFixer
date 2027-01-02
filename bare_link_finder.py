import pywikibot
import re
import bare_link_fixer
import requests
import time

from data_logger import logger as base_logger
logger = base_logger.getChild("fixer")

site = pywikibot.Site("en", "wikipedia")
site.login()

query = r"insource:/\<ref\>https?\:\/\/[^\<\s]+\<\/ref\>/"
results = site.search(query, total=25)

pattern = re.compile(r"<ref>(https?://[^<\s]+)</ref>", re.IGNORECASE)

for page in results:
    matches = pattern.findall(page.text)

    if not matches:
        continue

    print(f"\nPage: {page.title()}")
    logger.debug(f"Page: {page.title()}")
    for url in matches:
        print(url)
        logger.debug(f"{url}")
        start = time.monotonic()
        try:
            result = bare_link_fixer.get_citation_data(url)
            logger.debug(f"{result}")

        except requests.exceptions.Timeout:
            print(f"TIMEOUT: {url}")
            logger.error(f"TIMEOUT {url}")

        except requests.exceptions.RequestException as e:
            print(f"REQUEST ERROR: {url}: {e}")
            logger.error(f"REQUEST ERROR: {e}")
        except Exception as e:
            print(f"ERROR: {url}: {e}")
            logger.error(f"{str(e)}")
        elapsed = time.monotonic() - start
        if elapsed < 1:
            time.sleep(1 - elapsed)
