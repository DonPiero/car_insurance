import os
import logging
import structlog
from structlog import get_logger

def setup_logging(level: str = "INFO"):
    """Configure structlog for JSON logs and file output."""

    root_logger = logging.getLogger()

    # 🚫 Prevent duplicate handlers if setup_logging runs again
    if getattr(root_logger, "_configured", False):
        return structlog.get_logger()
    # Ensure the logs directory exists
    os.makedirs("logs", exist_ok=True)

    # Standard logging config — logs to file in append mode
    logging.basicConfig(
        level=level,
        format="%(message)s",
        handlers=[
            logging.FileHandler(os.path.join("logs", "app.log"),
                                mode="a",
                                encoding="utf-8"),
            logging.StreamHandler()  # ← add this so logs still appear in console too
        ]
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

    uvicorn_loggers = ("uvicorn", "uvicorn.error", "uvicorn.access", "fastapi")
    for name in uvicorn_loggers:
        logging.getLogger(name).handlers = logging.getLogger().handlers
        logging.getLogger(name).propagate = True


    root_logger._configured = True

    logger = get_logger()
    return logger

logger = setup_logging("INFO")
