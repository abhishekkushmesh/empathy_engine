"""
Logging configuration for Empathy Engine
"""

from loguru import logger
import sys

logger.remove()  # Remove default logger

logger.add(
    sys.stdout,
    format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}",
    level="INFO"
)

logger.add(
    "empathy_engine.log",
    rotation="1 MB",
    level="INFO"
)