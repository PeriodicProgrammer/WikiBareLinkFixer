import logging

logger = logging.getLogger("WikiBareLinkFixer")
logger.setLevel(logging.DEBUG)
logger.propagate = False

if not logger.handlers:
    handler = logging.FileHandler(
        "logger.log",
        mode="w",
        encoding="utf-8"
    )

    handler.setFormatter(
        logging.Formatter(
            "%(asctime)s %(levelname)s [%(name)s]: %(message)s"
        )
    )

    logger.addHandler(handler)
    