"""
Login Window

This module contains the login window for user authentication.
"""

import logging
from typing import Optional
from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, 
                           QPushButton, QMessageBox, QFrame, QSpacerItem, QSizePolicy,
                           QGraphicsDropShadowEffect, QCheckBox)
from PyQt5.QtCore import Qt, pyqtSignal, QTimer
from PyQt5.QtGui import QFont, QPixmap, QIcon, QColor
import bcrypt

from database.database_manager import DatabaseManager
from models import User
from ui.windows.main_window import MainWindow
from config.settings import Settings


class LoginWindow(QDialog):
    """Login window for user authentication."""
    
    # Signals
    login_successful = pyqtSignal(dict)  # Emit user data on successful login
    
    def __init__(self):
        super().__init__()
        self.logger = logging.getLogger(__name__)
        self.db_manager = DatabaseManager()
        self.main_window: Optional[MainWindow] = None
        
        self.setup_ui()
        self.setup_styling()
        self.connect_signals()
        
        # Set focus to username field
        self.username_input.setFocus()
    
    def setup_ui(self):
        """Set up the user interface."""
        self.setWindowTitle(f"{Settings.APP_NAME} - Login")
        self.setFixedSize(400, 500)
        self.setWindowFlags(Qt.Dialog | Qt.CustomizeWindowHint | Qt.WindowTitleHint)
        
        # Main layout
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(40, 40, 40, 40)
        main_layout.setSpacing(20)
        
        # Logo/Title section
        self.setup_header(main_layout)
        
        # Login form
        self.setup_login_form(main_layout)
        
        # Buttons
        self.setup_buttons(main_layout)
        
        # Footer
        self.setup_footer(main_layout)
        
        self.setLayout(main_layout)
    
    def setup_header(self, layout: QVBoxLayout):
        """Set up the header section with logo and title."""
        header_layout = QVBoxLayout()
        header_layout.setAlignment(Qt.AlignCenter)
        header_layout.setSpacing(10)
        
        # App title
        title_label = QLabel(Settings.APP_NAME)
        title_label.setObjectName("titleLabel")
        title_label.setAlignment(Qt.AlignCenter)
        title_font = QFont()
        title_font.setPointSize(24)
        title_font.setBold(True)
        title_label.setFont(title_font)
        header_layout.addWidget(title_label)
        
        # Subtitle
        subtitle_label = QLabel("Point of Sale System")
        subtitle_label.setObjectName("subtitleLabel")
        subtitle_label.setAlignment(Qt.AlignCenter)
        subtitle_font = QFont()
        subtitle_font.setPointSize(12)
        subtitle_label.setFont(subtitle_font)
        header_layout.addWidget(subtitle_label)
        
        layout.addLayout(header_layout)
        layout.addSpacing(20)
    
    def setup_login_form(self, layout: QVBoxLayout):
        """Set up the login form."""
        # Login form frame
        form_frame = QFrame()
        form_frame.setObjectName("loginFrame")
        form_layout = QVBoxLayout(form_frame)
        form_layout.setContentsMargins(30, 30, 30, 30)
        form_layout.setSpacing(20)
        
        # Username field
        username_layout = QVBoxLayout()
        username_layout.setSpacing(8)
        
        username_label = QLabel("Username:")
        username_label.setObjectName("fieldLabel")
        username_layout.addWidget(username_label)
        
        self.username_input = QLineEdit()
        self.username_input.setObjectName("loginInput")
        self.username_input.setPlaceholderText("Enter your username")
        self.username_input.setMinimumHeight(45)
        self.username_input.setMaximumHeight(45)
        username_layout.addWidget(self.username_input)
        
        form_layout.addLayout(username_layout)
        
        # Password field
        password_layout = QVBoxLayout()
        password_layout.setSpacing(8)
        
        password_label = QLabel("Password:")
        password_label.setObjectName("fieldLabel")
        password_layout.addWidget(password_label)
        
        self.password_input = QLineEdit()
        self.password_input.setObjectName("loginInput")
        self.password_input.setPlaceholderText("Enter your password")
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setMinimumHeight(45)
        self.password_input.setMaximumHeight(45)
        password_layout.addWidget(self.password_input)
        
        form_layout.addLayout(password_layout)
        
        # Remember me checkbox
        self.remember_checkbox = QCheckBox("Remember me")
        self.remember_checkbox.setObjectName("rememberCheckbox")
        form_layout.addWidget(self.remember_checkbox)
        
        layout.addWidget(form_frame)
    
    def setup_buttons(self, layout: QVBoxLayout):
        """Set up the login buttons."""
        button_layout = QVBoxLayout()
        button_layout.setSpacing(10)
        
        # Login button
        self.login_button = QPushButton("Login")
        self.login_button.setObjectName("primaryButton")
        self.login_button.setMinimumHeight(45)
        button_layout.addWidget(self.login_button)
        
        # Quick login buttons (for demo purposes)
        quick_login_layout = QHBoxLayout()
        quick_login_layout.setSpacing(10)
        
        self.admin_demo_button = QPushButton("Demo Admin")
        self.admin_demo_button.setObjectName("secondaryButton")
        self.admin_demo_button.setMinimumHeight(35)
        quick_login_layout.addWidget(self.admin_demo_button)
        
        self.staff_demo_button = QPushButton("Demo Staff")
        self.staff_demo_button.setObjectName("secondaryButton")
        self.staff_demo_button.setMinimumHeight(35)
        quick_login_layout.addWidget(self.staff_demo_button)
        
        button_layout.addLayout(quick_login_layout)
        
        layout.addLayout(button_layout)
    
    def setup_footer(self, layout: QVBoxLayout):
        """Set up the footer section."""
        layout.addSpacerItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))
        
        # Version info
        version_label = QLabel(f"Version {Settings.APP_VERSION}")
        version_label.setObjectName("versionLabel")
        version_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(version_label)
    
    def setup_styling(self):
        """Apply custom styling to the login window."""
        # Add drop shadow effect
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setXOffset(0)
        shadow.setYOffset(2)
        shadow.setColor(QColor(0, 0, 0, 80))
        self.setGraphicsEffect(shadow)
    
    def connect_signals(self):
        """Connect signals and slots."""
        self.login_button.clicked.connect(self.handle_login)
        self.admin_demo_button.clicked.connect(self.demo_admin_login)
        self.staff_demo_button.clicked.connect(self.demo_staff_login)
        
        # Enter key triggers login
        self.username_input.returnPressed.connect(self.password_input.setFocus)
        self.password_input.returnPressed.connect(self.handle_login)
    
    def handle_login(self):
        """Handle the login process."""
        username = self.username_input.text().strip()
        password = self.password_input.text()
        
        if not username or not password:
            self.show_error("Please enter both username and password.")
            return
        
        self.login_button.setEnabled(False)
        self.login_button.setText("Logging in...")
        
        # Use QTimer to allow UI to update
        QTimer.singleShot(100, lambda: self.perform_login(username, password))
    
    def perform_login(self, username: str, password: str):
        """Perform the actual login authentication."""
        try:
            session = self.db_manager.get_session()
            
            # Find user by username
            user = session.query(User).filter_by(username=username, is_active=True).first()
            
            if user and self.verify_password(password, user.password_hash):
                self.logger.info(f"User '{username}' logged in successfully")
                
                user_data = {
                    'id': user.id,
                    'username': user.username,
                    'role': user.role,
                    'first_name': user.first_name,
                    'last_name': user.last_name,
                    'email': user.email
                }
                
                self.open_main_window(user_data)
            else:
                self.logger.warning(f"Failed login attempt for username: {username}")
                self.show_error("Invalid username or password.")
        
        except Exception as e:
            self.logger.error(f"Login error: {e}")
            self.show_error("An error occurred during login. Please try again.")
        
        finally:
            session.close()
            self.reset_login_button()
    
    def verify_password(self, password: str, password_hash: str) -> bool:
        """Verify a password against its hash."""
        try:
            return bcrypt.checkpw(password.encode('utf-8'), password_hash.encode('utf-8'))
        except Exception as e:
            self.logger.error(f"Password verification error: {e}")
            return False
    
    def demo_admin_login(self):
        """Quick login as admin for demo purposes."""
        self.username_input.setText("admin")
        self.password_input.setText("admin123")
        self.handle_login()
    
    def demo_staff_login(self):
        """Quick login as staff for demo purposes."""
        self.username_input.setText("staff")
        self.password_input.setText("staff123")
        self.handle_login()
    
    def open_main_window(self, user_data: dict):
        """Open the main application window."""
        try:
            self.main_window = MainWindow(user_data)
            self.main_window.show()
            self.hide()
            
            # Connect to main window close event to show login again
            self.main_window.logout_requested.connect(self.show_login)
            
        except Exception as e:
            self.logger.error(f"Error opening main window: {e}")
            self.show_error("Failed to open main application window.")
    
    def show_login(self):
        """Show the login window again."""
        self.clear_inputs()
        self.show()
        self.username_input.setFocus()
    
    def clear_inputs(self):
        """Clear the input fields."""
        self.username_input.clear()
        self.password_input.clear()
        self.remember_checkbox.setChecked(False)
    
    def reset_login_button(self):
        """Reset the login button to its normal state."""
        self.login_button.setEnabled(True)
        self.login_button.setText("Login")
    
    def show_error(self, message: str):
        """Show an error message to the user."""
        QMessageBox.warning(self, "Login Error", message)
