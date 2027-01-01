import pywikibot
import re
import bare_link_fixer
import requests
import datetime
import time

site = pywikibot.Site("en", "wikipedia")
site.login()

query = r"insource:/\<ref\>https?\:\/\/[^\<\s]+\<\/ref\>/"
results = site.search(query, total=25)

pattern = re.compile(
    r"<ref>(https?://[^<\s]+)</ref>",
    re.IGNORECASE
)
start = datetime.datetime.now()
with open("log.txt", "w", encoding="utf-8") as f:
    for page in results:
        matches = pattern.findall(page.text)

        if not matches:
            continue

        print(f"\nPage: {page.title()}")
        f.write(f"\nPage: {page.title()}\n")

        for url in matches:
            print(url)
            f.write(f"{url}\n")
            start = datetime.datetime.now()
            try:
                result = bare_link_fixer.get_citation_data(url)
                f.write(f"\t{result}\n")

            except requests.exceptions.Timeout:
                print(f"TIMEOUT: {url}")
                f.write("\tTIMEOUT\n")

            except requests.exceptions.RequestException as e:
                print(f"REQUEST ERROR: {url}: {e}")
                f.write(f"\tREQUEST ERROR: {e}\n")

            except Exception as e:
                print(f"ERROR: {url}: {e}")
                f.write(f"\tERROR: {e}\n")
            elapsed = datetime.datetime.now()-start
            if elapsed < datetime.timedelta(seconds=1):
                time.sleep(1-elapsed.seconds)
        f.flush()