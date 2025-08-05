"""
Options Widget

This module contains the options/settings widget for theme and user preferences.
"""

import logging
from typing import Dict, Any
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                           QPushButton, QGroupBox, QRadioButton, QButtonGroup,
                           QSlider, QCheckBox, QComboBox, QSpinBox, QFrame)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont


class OptionsWidget(QWidget):
    """Options widget for user preferences and theme settings."""
    
    # Signals
    theme_changed = pyqtSignal(str)  # Emit theme name when changed
    
    def __init__(self, user_data: Dict[str, Any]):
        super().__init__()
        self.logger = logging.getLogger(__name__)
        self.user_data = user_data
        
        self.setup_ui()
        self.connect_signals()
    
    def setup_ui(self):
        """Set up the options interface."""
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(20)
        
        # Title
        title_label = QLabel("Options & Preferences")
        title_font = QFont()
        title_font.setPointSize(18)
        title_font.setBold(True)
        title_label.setFont(title_font)
        main_layout.addWidget(title_label)
        
        # Theme settings
        theme_group = self.create_theme_group()
        main_layout.addWidget(theme_group)
        
        # UI settings
        ui_group = self.create_ui_group()
        main_layout.addWidget(ui_group)
        
        # Advanced settings (admin only)
        if self.user_data.get('role') == 'admin':
            advanced_group = self.create_advanced_group()
            main_layout.addWidget(advanced_group)
        
        main_layout.addStretch()
    
    def create_theme_group(self):
        """Create theme selection group."""
        group = QGroupBox("Appearance")
        layout = QVBoxLayout(group)
        layout.setSpacing(10)
        
        # Theme selection
        theme_layout = QVBoxLayout()
        theme_layout.addWidget(QLabel("Color Theme:"))
        
        self.theme_group = QButtonGroup()
        
        # Light theme
        self.light_radio = QRadioButton("Light Theme")
        self.light_radio.setChecked(True)
        self.theme_group.addButton(self.light_radio, 0)
        theme_layout.addWidget(self.light_radio)
        
        # Dark theme
        self.dark_radio = QRadioButton("Dark Theme")
        self.theme_group.addButton(self.dark_radio, 1)
        theme_layout.addWidget(self.dark_radio)
        
        # Blue theme
        self.blue_radio = QRadioButton("Blue Theme")
        self.theme_group.addButton(self.blue_radio, 2)
        theme_layout.addWidget(self.blue_radio)
        
        layout.addLayout(theme_layout)
        
        # Font size
        font_layout = QHBoxLayout()
        font_layout.addWidget(QLabel("Font Size:"))
        
        self.font_slider = QSlider(Qt.Horizontal)
        self.font_slider.setMinimum(8)
        self.font_slider.setMaximum(16)
        self.font_slider.setValue(10)
        font_layout.addWidget(self.font_slider)
        
        self.font_size_label = QLabel("10px")
        font_layout.addWidget(self.font_size_label)
        
        layout.addLayout(font_layout)
        
        return group
    
    def create_ui_group(self):
        """Create UI preferences group."""
        group = QGroupBox("Interface")
        layout = QVBoxLayout(group)
        layout.setSpacing(10)
        
        # Show tooltips
        self.tooltips_check = QCheckBox("Show tooltips")
        self.tooltips_check.setChecked(True)
        layout.addWidget(self.tooltips_check)
        
        # Show status bar
        self.statusbar_check = QCheckBox("Show status bar")
        self.statusbar_check.setChecked(True)
        layout.addWidget(self.statusbar_check)
        
        # Auto-save interval
        autosave_layout = QHBoxLayout()
        autosave_layout.addWidget(QLabel("Auto-save interval (minutes):"))
        
        self.autosave_spinbox = QSpinBox()
        self.autosave_spinbox.setMinimum(1)
        self.autosave_spinbox.setMaximum(60)
        self.autosave_spinbox.setValue(5)
        autosave_layout.addWidget(self.autosave_spinbox)
        
        layout.addLayout(autosave_layout)
        
        return group
    
    def create_advanced_group(self):
        """Create advanced settings group (admin only)."""
        group = QGroupBox("Advanced Settings")
        layout = QVBoxLayout(group)
        layout.setSpacing(10)
        
        # System-wide theme default
        system_theme_layout = QVBoxLayout()
        system_theme_layout.addWidget(QLabel("Default theme for new users:"))
        
        self.system_theme_combo = QComboBox()
        self.system_theme_combo.addItems(["Light", "Dark", "Blue"])
        system_theme_layout.addWidget(self.system_theme_combo)
        
        layout.addLayout(system_theme_layout)
        
        # Debug mode
        self.debug_check = QCheckBox("Enable debug mode")
        layout.addWidget(self.debug_check)
        
        # Auto-backup
        self.backup_check = QCheckBox("Enable automatic database backup")
        self.backup_check.setChecked(True)
        layout.addWidget(self.backup_check)
        
        return group
    
    def connect_signals(self):
        """Connect signals and slots."""
        # Theme changes
        self.theme_group.buttonClicked.connect(self.on_theme_changed)
        
        # Font size changes
        self.font_slider.valueChanged.connect(self.on_font_size_changed)
        
        # Other settings
        self.tooltips_check.toggled.connect(self.on_tooltips_toggled)
        self.statusbar_check.toggled.connect(self.on_statusbar_toggled)
    
    def on_theme_changed(self, button):
        """Handle theme change."""
        theme_map = {
            self.light_radio: "light",
            self.dark_radio: "dark", 
            self.blue_radio: "blue"
        }
        
        theme_name = theme_map.get(button, "light")
        self.logger.info(f"Theme changed to: {theme_name}")
        self.theme_changed.emit(theme_name)
    
    def on_font_size_changed(self, value):
        """Handle font size change."""
        self.font_size_label.setText(f"{value}px")
        self.logger.debug(f"Font size changed to: {value}px")
    
    def on_tooltips_toggled(self, checked):
        """Handle tooltips toggle."""
        self.logger.debug(f"Tooltips {'enabled' if checked else 'disabled'}")
    
    def on_statusbar_toggled(self, checked):
        """Handle status bar toggle."""
        self.logger.debug(f"Status bar {'enabled' if checked else 'disabled'}")
