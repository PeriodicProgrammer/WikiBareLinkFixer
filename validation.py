from data_logger import logger as base_logger
import logging
import re

logger = base_logger.getChild("validation")

INVALID_TITLES = {
    re.compile("enable javascript to use search", re.IGNORECASE),
    re.compile("access denied", re.IGNORECASE),
    re.compile("403 forbidden", re.IGNORECASE),
    re.compile("404 not found", re.IGNORECASE),
    re.compile("captcha", re.IGNORECASE),
}

def validate(apis, zotero):
    confidence = {}
    #Checking
    confidence["status"] = validate_status(apis, zotero)
    confidence["title"] = validate_title(apis, zotero, confidence["status"])
    
    
    return confidence

def validate_status(apis, zotero):
    status = (1, 1)
    if apis is None and zotero is None:
        logger.error("Both searches failed")
        status = (0,0)
    elif apis is None:
        logger.warning("Custom searcher failed")
        status = (0, 1)
    elif zotero is None:
        logger.warning("Zotero failed")
        status = (1, 0)
    return status
def validate_title(api, zotero, status):
    if status == (1, 1):
        api = str(api.get("title"))
        zotero = zotero[0].get("title")
        if api is None and zotero is None:
            logger.warning("No title found")
            return (0, 0)
        elif api is None:
            logger.warning("Custom searcher found no title")
            if is_blacklisted(zotero):
                logger.warning(f"Zotero found invalid title:{zotero}")
                return (0, 0)
            return (0, 1)
        elif zotero is None:
            logger.warning("Zotero found no title")
            if is_blacklisted(api):
                logger.warning(f"Custom searcher found invalid title:{api}")
                return (0, 0)
            return (1, 0)
        else:
            if is_blacklisted(api) and is_blacklisted(zotero):
                logger.warning(f"Searchers found invalid title:{api} & {zotero}")
                return (0, 0)
            elif is_blacklisted(zotero):
                logger.warning(f"Zotero found invalid title:{zotero}")
                return (1, 0)
            elif is_blacklisted(api):
                logger.warning(f"Custome searcher found invalid title:{api}")
                return (0, 1)
            return (1, 1)
def is_blacklisted(title):
    for i in INVALID_TITLES:
        if i.match(title):
            return True
    return False