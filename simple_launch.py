#!/usr/bin/env python3
"""
Simple Launch Script for Cash Register Pro
Bypasses dependency issues for testing
"""

import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

try:
    from PyQt5.QtWidgets import QApplication
    from PyQt5.QtCore import Qt
    from ui.windows.login_window import LoginWindow
    
    def main():
        app = QApplication(sys.argv)
        app.setApplicationName("Cash Register Pro")
        app.setApplicationVersion("1.0")
        
        # Apply basic styling
        try:
            with open("resources/styles/main.qss", "r", encoding="utf-8") as f:
                app.setStyleSheet(f.read())
        except Exception as e:
            print(f"Warning: Could not load stylesheet: {e}")
        
        # Create and show login window
        login_window = LoginWindow()
        login_window.show()
        
        return app.exec_()

    if __name__ == "__main__":
        sys.exit(main())
        
except ImportError as e:
    print(f"Import error: {e}")
    print("\nPlease ensure PyQt5 is installed:")
    print("pip install PyQt5")
    sys.exit(1)
except Exception as e:
    print(f"Application error: {e}")
    sys.exit(1)
