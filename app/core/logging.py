from loguru import logger
import sys

def configure_logging():
    logger.remove()
    logger.add(sys.stderr, level="INFO", backtrace=False, diagnose=False,
               format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level}</level> | {message}")
