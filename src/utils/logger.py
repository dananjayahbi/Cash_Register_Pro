"""
Logging Configuration

This module sets up logging for the Cash Register Pro application.
"""

import logging
import logging.handlers
from pathlib import Path
from config.settings import Settings


def setup_logger():
    """Set up application-wide logging configuration."""
    # Ensure logs directory exists
    Settings.ensure_directories()
    
    # Create log file path
    log_file = Settings.LOGS_DIR / "cash_register_pro.log"
    
    # Configure root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(getattr(logging, Settings.LOG_LEVEL))
    
    # Remove existing handlers
    for handler in root_logger.handlers[:]:
        root_logger.removeHandler(handler)
    
    # Create formatter
    formatter = logging.Formatter(
        Settings.LOG_FORMAT,
        datefmt=Settings.LOG_DATE_FORMAT
    )
    
    # File handler with rotation
    file_handler = logging.handlers.RotatingFileHandler(
        log_file,
        maxBytes=Settings.MAX_LOG_SIZE,
        backupCount=Settings.MAX_LOG_FILES,
        encoding='utf-8'
    )
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)
    root_logger.addHandler(file_handler)
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(getattr(logging, Settings.LOG_LEVEL))
    console_handler.setFormatter(formatter)
    root_logger.addHandler(console_handler)
    
    # Log startup message
    logger = logging.getLogger(__name__)
    logger.info(f"Logging initialized for {Settings.APP_NAME} v{Settings.APP_VERSION}")
    logger.info(f"Log file: {log_file}")


def get_logger(name: str) -> logging.Logger:
    """Get a logger instance for a specific module."""
    return logging.getLogger(name)
