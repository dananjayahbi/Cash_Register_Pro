"""
Main Window

This module contains the main application window with role-based navigation.
"""

import logging
from typing import Dict, Any, Optional
from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                           QTabWidget, QLabel, QPushButton, QStatusBar, QMenuBar,
                           QAction, QMessageBox, QSplitter, QFrame, QStackedWidget)
from PyQt5.QtCore import Qt, pyqtSignal, QTimer
from PyQt5.QtGui import QFont, QIcon, QPixmap

from config.settings import Settings
from ui.components.pos_widget import POSWidget
from ui.components.reports_widget import ReportsWidget
from ui.components.settings_widget import SettingsWidget
from ui.components.charts_widget import ChartsWidget
from ui.components.statistics_widget import StatisticsWidget
from ui.components.options_widget import OptionsWidget


class MainWindow(QMainWindow):
    """Main application window with role-based interface."""
    
    # Signals
    logout_requested = pyqtSignal()
    user_changed = pyqtSignal(dict)
    
    def __init__(self, user_data: Dict[str, Any]):
        super().__init__()
        self.logger = logging.getLogger(__name__)
        self.user_data = user_data
        self.current_theme = "light"  # Default theme
        
        # Widget references
        self.pos_widget: Optional[POSWidget] = None
        self.reports_widget: Optional[ReportsWidget] = None
        self.settings_widget: Optional[SettingsWidget] = None
        self.charts_widget: Optional[ChartsWidget] = None
        self.statistics_widget: Optional[StatisticsWidget] = None
        self.options_widget: Optional[OptionsWidget] = None
        
        self.setup_ui()
        self.setup_menu_bar()
        self.setup_status_bar()
        self.connect_signals()
        
        self.logger.info(f"Main window opened for user: {user_data.get('username')} ({user_data.get('role')})")
    
    def setup_ui(self):
        """Set up the main user interface."""
        self.setWindowTitle(f"{Settings.APP_NAME} - {self.user_data.get('first_name', '')} {self.user_data.get('last_name', '')}")
        self.setMinimumSize(Settings.WINDOW_MIN_WIDTH, Settings.WINDOW_MIN_HEIGHT)
        self.resize(Settings.WINDOW_DEFAULT_WIDTH, Settings.WINDOW_DEFAULT_HEIGHT)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Header with navigation tabs
        self.setup_header(main_layout)
        
        # Main content area
        self.setup_content_area(main_layout)
    
    def setup_header(self, layout: QVBoxLayout):
        """Set up the header with navigation tabs."""
        header_frame = QFrame()
        header_frame.setObjectName("headerFrame")
        header_frame.setFixedHeight(80)
        
        header_layout = QHBoxLayout(header_frame)
        header_layout.setContentsMargins(20, 10, 20, 10)
        header_layout.setSpacing(20)
        
        # App logo/title section
        logo_layout = QVBoxLayout()
        logo_layout.setSpacing(2)
        
        app_title = QLabel(Settings.APP_NAME)
        app_title.setObjectName("appTitle")
        logo_font = QFont()
        logo_font.setPointSize(16)
        logo_font.setBold(True)
        app_title.setFont(logo_font)
        logo_layout.addWidget(app_title)
        
        user_info = QLabel(f"Welcome, {self.user_data.get('first_name', 'User')}")
        user_info.setObjectName("userInfo")
        user_font = QFont()
        user_font.setPointSize(10)
        user_info.setFont(user_font)
        logo_layout.addWidget(user_info)
        
        header_layout.addLayout(logo_layout)
        
        # Navigation tabs
        self.setup_navigation_tabs(header_layout)
        
        # User controls (logout, etc.)
        self.setup_user_controls(header_layout)
        
        layout.addWidget(header_frame)
    
    def setup_navigation_tabs(self, layout: QHBoxLayout):
        """Set up navigation tabs based on user role."""
        nav_frame = QFrame()
        nav_frame.setObjectName("navFrame")
        nav_layout = QHBoxLayout(nav_frame)
        nav_layout.setContentsMargins(20, 0, 20, 0)
        nav_layout.setSpacing(10)
        
        # Create navigation buttons
        self.nav_buttons = {}
        
        # Home tab (available to all users)
        home_btn = self.create_nav_button("Home", "home")
        nav_layout.addWidget(home_btn)
        self.nav_buttons["home"] = home_btn
        
        # Role-based tabs
        if self.user_data.get('role') == 'admin':
            # Admin has access to all features
            reports_btn = self.create_nav_button("Reports", "reports")
            nav_layout.addWidget(reports_btn)
            self.nav_buttons["reports"] = reports_btn
            
            settings_btn = self.create_nav_button("Settings", "settings")
            nav_layout.addWidget(settings_btn)
            self.nav_buttons["settings"] = settings_btn
            
            charts_btn = self.create_nav_button("Charts", "charts")
            nav_layout.addWidget(charts_btn)
            self.nav_buttons["charts"] = charts_btn
            
            statistics_btn = self.create_nav_button("Statistics", "statistics")
            nav_layout.addWidget(statistics_btn)
            self.nav_buttons["statistics"] = statistics_btn
        
        # Options tab (available to all users)
        options_btn = self.create_nav_button("Options", "options")
        nav_layout.addWidget(options_btn)
        self.nav_buttons["options"] = options_btn
        
        # Add spacer
        nav_layout.addStretch()
        
        layout.addWidget(nav_frame)
    
    def create_nav_button(self, text: str, page_id: str) -> QPushButton:
        """Create a navigation button."""
        button = QPushButton(text)
        button.setObjectName("navButton")
        button.setCheckable(True)
        button.setMinimumSize(100, 40)
        button.clicked.connect(lambda: self.switch_page(page_id))
        return button
    
    def setup_user_controls(self, layout: QHBoxLayout):
        """Set up user control buttons."""
        controls_layout = QHBoxLayout()
        controls_layout.setSpacing(10)
        
        # User role indicator
        role_label = QLabel(f"({self.user_data.get('role', '').title()})")
        role_label.setObjectName("roleLabel")
        controls_layout.addWidget(role_label)
        
        # Logout button
        self.logout_button = QPushButton("Logout")
        self.logout_button.setObjectName("logoutButton")
        self.logout_button.setMinimumSize(80, 35)
        self.logout_button.clicked.connect(self.handle_logout)
        controls_layout.addWidget(self.logout_button)
        
        layout.addLayout(controls_layout)
    
    def setup_content_area(self, layout: QVBoxLayout):
        """Set up the main content area."""
        # Create stacked widget to hold different pages
        self.content_stack = QStackedWidget()
        self.content_stack.setObjectName("contentStack")
        
        # Initialize pages
        self.initialize_pages()
        
        layout.addWidget(self.content_stack)
        
        # Set initial page to Home
        self.switch_page("home")
    
    def initialize_pages(self):
        """Initialize all application pages."""
        # Home page (POS)
        self.pos_widget = POSWidget(self.user_data)
        self.content_stack.addWidget(self.pos_widget)
        
        # Options page (available to all)
        self.options_widget = OptionsWidget(self.user_data)
        self.content_stack.addWidget(self.options_widget)
        
        # Admin-only pages
        if self.user_data.get('role') == 'admin':
            # Reports page
            self.reports_widget = ReportsWidget(self.user_data)
            self.content_stack.addWidget(self.reports_widget)
            
            # Settings page
            self.settings_widget = SettingsWidget(self.user_data)
            self.content_stack.addWidget(self.settings_widget)
            
            # Charts page
            self.charts_widget = ChartsWidget(self.user_data)
            self.content_stack.addWidget(self.charts_widget)
            
            # Statistics page
            self.statistics_widget = StatisticsWidget(self.user_data)
            self.content_stack.addWidget(self.statistics_widget)
    
    def switch_page(self, page_id: str):
        """Switch to a specific page."""
        # Update navigation button states
        for btn_id, button in self.nav_buttons.items():
            button.setChecked(btn_id == page_id)
        
        # Switch to the appropriate widget
        widget_map = {
            "home": self.pos_widget,
            "reports": self.reports_widget,
            "settings": self.settings_widget,
            "charts": self.charts_widget,
            "statistics": self.statistics_widget,
            "options": self.options_widget
        }
        
        widget = widget_map.get(page_id)
        if widget:
            self.content_stack.setCurrentWidget(widget)
            self.logger.debug(f"Switched to page: {page_id}")
    
    def setup_menu_bar(self):
        """Set up the menu bar."""
        menubar = self.menuBar()
        menubar.setObjectName("menuBar")
        
        # File menu
        file_menu = menubar.addMenu("File")
        
        # New transaction action
        new_transaction_action = QAction("New Transaction", self)
        new_transaction_action.setShortcut("Ctrl+N")
        new_transaction_action.triggered.connect(lambda: self.switch_page("home"))
        file_menu.addAction(new_transaction_action)
        
        file_menu.addSeparator()
        
        # Exit action
        exit_action = QAction("Exit", self)
        exit_action.setShortcut("Ctrl+Q")
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # View menu
        view_menu = menubar.addMenu("View")
        
        # Theme actions
        theme_menu = view_menu.addMenu("Theme")
        
        light_theme_action = QAction("Light Theme", self)
        light_theme_action.setCheckable(True)
        light_theme_action.setChecked(True)
        light_theme_action.triggered.connect(lambda: self.change_theme("light"))
        theme_menu.addAction(light_theme_action)
        
        dark_theme_action = QAction("Dark Theme", self)
        dark_theme_action.setCheckable(True)
        dark_theme_action.triggered.connect(lambda: self.change_theme("dark"))
        theme_menu.addAction(dark_theme_action)
        
        # Help menu
        help_menu = menubar.addMenu("Help")
        
        about_action = QAction("About", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
    
    def setup_status_bar(self):
        """Set up the status bar."""
        status_bar = self.statusBar()
        status_bar.setObjectName("statusBar")
        
        # Status message
        self.status_label = QLabel("Ready")
        status_bar.addWidget(self.status_label)
        
        # Connection status
        status_bar.addPermanentWidget(QLabel("Database: Connected"))
        
        # User info
        user_status = QLabel(f"User: {self.user_data.get('username')} | Role: {self.user_data.get('role').title()}")
        status_bar.addPermanentWidget(user_status)
    
    def connect_signals(self):
        """Connect signals and slots."""
        # Connect options widget theme change signal
        if self.options_widget:
            self.options_widget.theme_changed.connect(self.change_theme)
    
    def change_theme(self, theme_name: str):
        """Change the application theme."""
        self.current_theme = theme_name
        self.logger.info(f"Theme changed to: {theme_name}")
        
        # Here you would load and apply the theme stylesheet
        # For now, we'll just update the status
        self.status_label.setText(f"Theme changed to {theme_name}")
        
        # Reset status after 3 seconds
        QTimer.singleShot(3000, lambda: self.status_label.setText("Ready"))
    
    def handle_logout(self):
        """Handle user logout."""
        reply = QMessageBox.question(
            self, 
            "Logout", 
            "Are you sure you want to logout?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            self.logger.info(f"User {self.user_data.get('username')} logged out")
            self.logout_requested.emit()
            self.close()
    
    def show_about(self):
        """Show about dialog."""
        QMessageBox.about(
            self,
            "About Cash Register Pro",
            f"""
            <h3>{Settings.APP_NAME}</h3>
            <p>Version: {Settings.APP_VERSION}</p>
            <p>A modern Point of Sale system for retail businesses.</p>
            <p>Built with PyQt5 and SQLite.</p>
            <p><b>Current User:</b> {self.user_data.get('first_name')} {self.user_data.get('last_name')}</p>
            <p><b>Role:</b> {self.user_data.get('role').title()}</p>
            """
        )
    
    def update_status(self, message: str, timeout: int = 0):
        """Update status bar message."""
        self.status_label.setText(message)
        if timeout > 0:
            QTimer.singleShot(timeout, lambda: self.status_label.setText("Ready"))
    
    def closeEvent(self, event):
        """Handle window close event."""
        reply = QMessageBox.question(
            self,
            "Exit Application",
            "Are you sure you want to exit?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            self.logger.info("Application closing")
            event.accept()
        else:
            event.ignore()
