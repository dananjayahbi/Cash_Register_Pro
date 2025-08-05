#!/usr/bin/env python3
"""
Cash Register Pro - Main Application Entry Point

A production-grade Point of Sale desktop application for retail businesses.
Built with PyQt5 and SQLite.

Author: Cash Register Pro Team
Version: 1.0.0
"""

import sys
import os
import logging
from pathlib import Path

# Add src directory to Python path
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

from PyQt5.QtWidgets import QApplication, QMessageBox
from PyQt5.QtCore import Qt, QDir
from PyQt5.QtGui import QIcon

from config.settings import Settings
from database.database_manager import DatabaseManager
from ui.windows.login_window import LoginWindow
from utils.logger import setup_logger


def setup_application():
    """Setup the application with proper configurations."""
    app = QApplication(sys.argv)
    app.setApplicationName("Cash Register Pro")
    app.setApplicationVersion("1.0.0")
    app.setOrganizationName("Cash Register Pro")
    app.setOrganizationDomain("cashregisterpro.com")
    
    # Set application icon
    icon_path = Path(__file__).parent / "resources" / "icons" / "app_icon.png"
    if icon_path.exists():
        app.setWindowIcon(QIcon(str(icon_path)))
    
    # Enable high DPI scaling
    app.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    app.setAttribute(Qt.AA_UseHighDpiPixmaps, True)
    
    return app


def initialize_database():
    """Initialize the database and create tables if they don't exist."""
    try:
        db_manager = DatabaseManager()
        db_manager.initialize_database()
        return True
    except Exception as e:
        logging.error(f"Failed to initialize database: {e}")
        return False


def main():
    """Main application entry point."""
    # Setup logging
    setup_logger()
    logger = logging.getLogger(__name__)
    
    logger.info("Starting Cash Register Pro application...")
    
    try:
        # Setup Qt application
        app = setup_application()
        
        # Initialize database
        if not initialize_database():
            QMessageBox.critical(
                None, 
                "Database Error", 
                "Failed to initialize database. Please check the logs for more details."
            )
            return 1
        
        # Load application stylesheet
        stylesheet_path = Path(__file__).parent / "resources" / "styles" / "main.qss"
        if stylesheet_path.exists():
            with open(stylesheet_path, 'r', encoding='utf-8') as f:
                app.setStyleSheet(f.read())
        
        # Create and show login window
        login_window = LoginWindow()
        login_window.show()
        
        # Start the application event loop
        result = app.exec_()
        
        logger.info("Application closed successfully")
        return result
        
    except Exception as e:
        logger.critical(f"Critical error in main application: {e}", exc_info=True)
        if 'app' in locals():
            QMessageBox.critical(
                None, 
                "Critical Error", 
                f"A critical error occurred: {str(e)}\n\nPlease check the logs for more details."
            )
        return 1


if __name__ == "__main__":
    sys.exit(main())
