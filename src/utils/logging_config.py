# src/utils/logging_config.py
"""
Configures logging for the application.
"""

import logging
import sys
import os
from src.config import settings

def setup_logging():
    """Sets up logging based on configuration."""
    log_level = getattr(logging, settings.LOGGING_LEVEL.upper(), logging.INFO)
    log_formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')

    # Get the root logger
    logger = logging.getLogger() # Get root logger
    # Clear existing handlers (important if this function is called multiple times)
    if logger.hasHandlers():
        logger.handlers.clear()

    logger.setLevel(log_level) # Set level on root logger

    # Console Handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(log_formatter)
    logger.addHandler(console_handler)

    # File Handler (optional)
    log_file_path = os.path.join(settings.LOG_DIR, f"{settings.PROJECT_NAME.lower().replace(' ', '_')}.log")
    try:
        file_handler = logging.FileHandler(log_file_path)
        file_handler.setFormatter(log_formatter)
        logger.addHandler(file_handler)
        logging.info(f"Logging to console and file: {log_file_path}")
    except Exception as e:
        logging.error(f"Failed to set up file logging to {log_file_path}: {e}", exc_info=True)
        logging.info("Logging to console only.")

# Example usage: Call setup_logging() once at the start of your application.
# Then in other modules:
# import logging
# logger = logging.getLogger(__name__)
# logger.info("This is an info message.")
# logger.debug("This is a debug message.")

if __name__ == '__main__':
    setup_logging()
    logging.getLogger().info("Logging setup complete.")
    logging.getLogger("my_module").debug("This debug message might not show depending on LOGGING_LEVEL.")
    logging.getLogger("my_module").info("This info message should show.")
    logging.getLogger("my_module").warning("This is a warning.")