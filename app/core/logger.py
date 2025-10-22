import os
import logging
import structlog

LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "app.log")


def setup_logging(level: str = "INFO"):
    """Configure structlog for JSON logs and file output."""

    # Ensure the logs directory exists
    os.makedirs(LOG_DIR, exist_ok=True)

    # Standard logging config — logs to file in append mode
    logging.basicConfig(
        level=level,
        format="%(message)s",
        handlers=[
            logging.FileHandler(LOG_FILE, mode="a", encoding="utf-8"),
            logging.StreamHandler()  # also print to console
        ],
    )

    structlog.configure(
        processors=[
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.add_log_level,
            structlog.processors.StackInfoRenderer(),
            structlog.processors.format_exc_info,
            structlog.processors.JSONRenderer()   # <-- JSON logs
        ],
        wrapper_class=structlog.make_filtering_bound_logger(logging.getLevelName(level)),
        cache_logger_on_first_use=True,
    )

    logger = structlog.get_logger()
    logger.info("Logging initialized", log_file=LOG_FILE)
    return logger