import requests
import re
from urllib.parse import urlparse
from config import HEADER

def is_pmc(url):
    parsed = urlparse(url)
    return (
        parsed.hostname in {"www.ncbi.nlm.nih.gov", "pmc.ncbi.nlm.nih.gov"}
        and (
            parsed.path.startswith("/pmc/articles/")
            or parsed.path.startswith("/articles/")
        )
    )


def get_pmc_metadata(url):
    match = re.search(r"PMC\d+", url, re.IGNORECASE)

    if not match:
        raise ValueError("Could not find PMC ID")

    pmc_id = match.group().upper()

    api = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"

    response = requests.get(
        api,
        params={
            "query": f"PMCID:{pmc_id}",
            "format": "json",
            "resultType": "core"
        },
        headers=HEADER,
        timeout=10
    )

    response.raise_for_status()

    data = response.json()
    results = data.get("resultList", {}).get("result", [])

    if not results:
        raise ValueError(
            f"No article found for {pmc_id}. "
            f"API response: {data}"
        )

    return results[0]
def get_pmd(url):
    fields = {}
    data = get_pmc_metadata(url)
    #print(data)
    fields["title"] = data.get("title")
    fields["publisher"] = (
        data.get("journalInfo", {})
            .get("journal", {})
            .get("title")
    )
    fields["author"] = [
        author.get("fullName")
        for author in data.get("authorList", {}).get("author", [])
    ]
    fields["year"] = data.get("pubYear")
    fields["pub_date"] = data.get("firstPublicationDate")
    fields["doi"] = data.get("doi")
    fields["open"] = data.get("isOpenAccess")
    fields["lang"] = data.get("language")
    fields["pmid"] = data.get("pmid")
    fields["pmc"] = data.get("pmcid")
    fields["pages"] = data.get("pageInfo")
    journalInfo = data.get("journalInfo", {})
    fields["vol"] = journalInfo.get("volume")
    fields["issue"] = journalInfo.get("issue")
    fields["journal"] = journalInfo.get("journal", {}).get("title")

    return fields