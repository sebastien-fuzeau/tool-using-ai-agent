from __future__ import annotations

import logging
import os
import sys


def setup_logging() -> None:
    """
    Configure le logging global.
    - niveau configurable via LOG_LEVEL (INFO par défaut)
    - sortie console (stdout)
    - format lisible + horodaté
    """
    level_str = os.getenv("LOG_LEVEL", "INFO").upper()
    level = getattr(logging, level_str, logging.INFO)

    logging.basicConfig(
        level=level,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        handlers=[logging.StreamHandler(sys.stdout)],
    )
