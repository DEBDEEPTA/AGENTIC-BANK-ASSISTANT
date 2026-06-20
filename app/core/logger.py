from pathlib import Path

from loguru import logger

BASE_DIR = Path(__file__).resolve().parent.parent.parent

LOG_DIR = BASE_DIR / "logs"

LOG_DIR.mkdir(
    exist_ok=True,
    parents=True
)

logger.remove()

logger.add(
    LOG_DIR / "app.log",
    level="INFO",
    rotation="10 MB"
)

logger.add(
    LOG_DIR / "error.log",
    level="ERROR",
    rotation="10 MB"
)