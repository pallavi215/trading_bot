import logging
import sys

def setup_logging(log_file="trading_bot.log"):
    """
    Configures logging to output to both a file and standard output.
    Logs every API request, response, and error.
    """
    logger = logging.getLogger("trading_bot")
    logger.setLevel(logging.INFO)

    # Prevent adding handlers multiple times if called again
    if not logger.handlers:
        formatter = logging.Formatter(
            fmt="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )

        # File Handler
        file_handler = logging.FileHandler(log_file)
        file_handler.setFormatter(formatter)
        file_handler.setLevel(logging.INFO)

        # Stream Handler (for console output)
        stream_handler = logging.StreamHandler(sys.stdout)
        stream_handler.setFormatter(formatter)
        stream_handler.setLevel(logging.WARNING) # Only log warnings/errors to console to keep CLI output clean

        logger.addHandler(file_handler)
        logger.addHandler(stream_handler)

    return logger

logger = setup_logging()
