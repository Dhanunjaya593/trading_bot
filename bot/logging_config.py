import logging
from logging.handlers import RotatingFileHandler
import os

def setup_logging():
    if not os.path.isdir("logs"):
        os.mkdir("logs")

    logger = logging.getLogger()
    logger.setLevel(logging.INFO)

    handler = RotatingFileHandler(
        "logs/trading_bot.log",
        maxBytes=5_000_000,
        backupCount=3
    )

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    handler.setFormatter(formatter)
    logger.addHandler(handler)
