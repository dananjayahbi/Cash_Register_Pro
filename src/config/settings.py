"""
Application Settings Configuration

This module contains all configuration settings for the Cash Register Pro application.
"""

import os
from pathlib import Path
from typing import Dict, Any


class Settings:
    """Application settings and configuration."""
    
    # Application Information
    APP_NAME = "Cash Register Pro"
    APP_VERSION = "1.0.0"
    APP_AUTHOR = "Cash Register Pro Team"
    
    # Paths
    BASE_DIR = Path(__file__).parent.parent.parent
    SRC_DIR = BASE_DIR / "src"
    RESOURCES_DIR = BASE_DIR / "resources"
    DATA_DIR = BASE_DIR / "data"
    LOGS_DIR = BASE_DIR / "logs"
    
    # Database Configuration
    DATABASE_NAME = "cash_register_pro.db"
    DATABASE_PATH = DATA_DIR / DATABASE_NAME
    
    # UI Configuration
    WINDOW_MIN_WIDTH = 1200
    WINDOW_MIN_HEIGHT = 800
    WINDOW_DEFAULT_WIDTH = 1400
    WINDOW_DEFAULT_HEIGHT = 900
    
    # Styling
    STYLE_SHEET_PATH = RESOURCES_DIR / "styles" / "main.qss"
    THEME_COLORS = {
        'primary': '#0078D4',
        'primary_hover': '#106EBE',
        'primary_pressed': '#005A9E',
        'secondary': '#F0F0F0',
        'background': '#FFFFFF',
        'text_primary': '#000000',
        'text_secondary': '#666666',
        'border': '#E0E0E0',
        'success': '#107C10',
        'warning': '#FF8C00',
        'error': '#D13438',
        'highlight': '#FFD700'
    }
    
    # Business Configuration
    DEFAULT_CURRENCY = "LKR"
    DEFAULT_TAX_RATE = 0.0  # 0% tax rate for Sri Lanka (adjust as needed)
    
    # Security Configuration
    BCRYPT_ROUNDS = 12
    SESSION_TIMEOUT = 3600  # 1 hour in seconds
    
    # Logging Configuration
    LOG_LEVEL = "INFO"
    LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    LOG_DATE_FORMAT = "%Y-%m-%d %H:%M:%S"
    MAX_LOG_FILES = 10
    MAX_LOG_SIZE = 10 * 1024 * 1024  # 10MB
    
    # Report Configuration
    REPORTS_DIR = DATA_DIR / "reports"
    BACKUP_DIR = DATA_DIR / "backups"
    
    # Default User Roles
    USER_ROLES = {
        'ADMIN': 'admin',
        'STAFF': 'staff'
    }
    
    # Default Categories (for initial setup)
    DEFAULT_CATEGORIES = [
        'Books',
        'Sacraments',
        'DVD/CD',
        'Bible',
        'Christmas',
        'Novenas',
        'Images',
        'Cards',
        'Jewelry',
        'Clothing',
        'Gift Cards'
    ]
    
    # Payment Methods
    DEFAULT_PAYMENT_METHODS = [
        'Cash',
        'Credit Card',
        'Debit Card',
        'Bank Transfer'
    ]
    
    # Units
    DEFAULT_UNITS = [
        'piece',
        'box',
        'pack',
        'dozen',
        'kg',
        'gram',
        'liter',
        'meter'
    ]
    
    @classmethod
    def ensure_directories(cls):
        """Ensure all required directories exist."""
        directories = [cls.DATA_DIR, cls.LOGS_DIR, cls.REPORTS_DIR, cls.BACKUP_DIR]
        for directory in directories:
            directory.mkdir(parents=True, exist_ok=True)
    
    @classmethod
    def get_database_url(cls) -> str:
        """Get the database URL for SQLAlchemy."""
        cls.ensure_directories()
        return f"sqlite:///{cls.DATABASE_PATH}"
    
    @classmethod
    def get_theme_color(cls, color_name: str) -> str:
        """Get a theme color by name."""
        return cls.THEME_COLORS.get(color_name, '#000000')
    
    @classmethod
    def get_config_dict(cls) -> Dict[str, Any]:
        """Get configuration as a dictionary."""
        return {
            'app_name': cls.APP_NAME,
            'app_version': cls.APP_VERSION,
            'database_path': str(cls.DATABASE_PATH),
            'window_size': (cls.WINDOW_DEFAULT_WIDTH, cls.WINDOW_DEFAULT_HEIGHT),
            'theme_colors': cls.THEME_COLORS,
            'user_roles': cls.USER_ROLES
        }
