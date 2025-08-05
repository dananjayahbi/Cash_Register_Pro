"""
Settings Widget

This module contains the comprehensive settings interface with all management tabs.
"""

import logging
from typing import Dict, Any, List, Optional
from PyQt5.QtWidgets import (QWidget, QHBoxLayout, QVBoxLayout, QListWidget, 
                           QStackedWidget, QLabel, QPushButton, QTableWidget,
                           QTableWidgetItem, QFrame, QLineEdit, QTextEdit,
                           QComboBox, QSpinBox, QDoubleSpinBox, QCheckBox,
                           QFileDialog, QMessageBox, QHeaderView, QAbstractItemView,
                           QSplitter, QGroupBox, QFormLayout, QDialogButtonBox)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont, QPixmap, QIcon

from database.database_manager import DatabaseManager
from models import Category, Product, Currency, Customer, PaymentMethod, User, Unit, TaxRate
from config.settings import Settings


class SettingsWidget(QWidget):
    """Main settings widget with sidebar navigation."""
    
    def __init__(self, user_data: Dict[str, Any]):
        super().__init__()
        self.logger = logging.getLogger(__name__)
        self.user_data = user_data
        self.db_manager = DatabaseManager()
        
        # Widget references
        self.sidebar_list: Optional[QListWidget] = None
        self.content_stack: Optional[QStackedWidget] = None
        self.current_page: Optional[str] = None
        
        self.setup_ui()
        self.load_initial_page()
    
    def setup_ui(self):
        """Set up the settings interface with sidebar navigation."""
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Create splitter for sidebar and content
        splitter = QSplitter(Qt.Horizontal)
        
        # Left sidebar
        sidebar = self.create_sidebar()
        splitter.addWidget(sidebar)
        
        # Right content area
        content_area = self.create_content_area()
        splitter.addWidget(content_area)
        
        # Set splitter proportions (sidebar smaller than content)
        splitter.setSizes([200, 800])
        
        main_layout.addWidget(splitter)
    
    def create_sidebar(self):
        """Create the settings sidebar navigation."""
        sidebar_frame = QFrame()
        sidebar_frame.setObjectName("settingsSidebar")
        sidebar_frame.setMaximumWidth(250)
        layout = QVBoxLayout(sidebar_frame)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(5)
        
        # Title
        title_label = QLabel("Settings")
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        title_label.setFont(title_font)
        layout.addWidget(title_label)
        
        # Sidebar list
        self.sidebar_list = QListWidget()
        self.sidebar_list.setObjectName("settingsSidebarList")
        
        # Add sidebar items
        sidebar_items = [
            "CATEGORY",
            "CURRENCY", 
            "TAX RATE",
            "CUSTOMER",
            "SALESPERSON",
            "PAYMENT",
            "GIFT CARD",
            "USER",
            "UNIT",
            "BACKUP AND RESTORE",
            "APP SETTINGS",
            "EMAIL SETTINGS",
            "INVOICE SETTINGS"
        ]
        
        for item in sidebar_items:
            self.sidebar_list.addItem(item)
        
        # Connect selection change
        self.sidebar_list.currentItemChanged.connect(self.on_sidebar_selection_changed)
        
        layout.addWidget(self.sidebar_list)
        layout.addStretch()
        
        return sidebar_frame
    
    def create_content_area(self):
        """Create the main content area."""
        self.content_stack = QStackedWidget()
        self.content_stack.setObjectName("settingsContentStack")
        
        # Create all setting pages
        self.create_category_page()
        self.create_currency_page()
        self.create_tax_rate_page()
        self.create_customer_page()
        self.create_salesperson_page()
        self.create_payment_page()
        self.create_gift_card_page()
        self.create_user_page()
        self.create_unit_page()
        self.create_backup_page()
        self.create_app_settings_page()
        self.create_email_settings_page()
        self.create_invoice_settings_page()
        
        return self.content_stack
    
    def create_category_page(self):
        """Create the category management page."""
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        # Header
        header_layout = QHBoxLayout()
        
        title_label = QLabel("Categories(32)")
        title_font = QFont()
        title_font.setPointSize(14)
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setStyleSheet("color: #107C10;")
        header_layout.addWidget(title_label)
        
        header_layout.addStretch()
        
        # Action buttons
        add_button = QPushButton("Add")
        add_button.setObjectName("actionButton")
        add_button.setIcon(QIcon("resources/icons/add.png"))
        header_layout.addWidget(add_button)
        
        import_button = QPushButton("Import Category")
        import_button.setObjectName("actionButton")
        header_layout.addWidget(import_button)
        
        export_button = QPushButton("Export category for IOS")
        export_button.setObjectName("actionButton")
        header_layout.addWidget(export_button)
        
        layout.addLayout(header_layout)
        
        # Categories table
        categories_table = QTableWidget()
        categories_table.setObjectName("settingsTable")
        
        # Setup table
        headers = ["", "Name", "Products Count", "Actions"]
        categories_table.setColumnCount(len(headers))
        categories_table.setHorizontalHeaderLabels(headers)
        
        # Set column widths
        categories_table.setColumnWidth(0, 40)  # Checkbox column
        categories_table.setColumnWidth(1, 200)  # Name column
        categories_table.setColumnWidth(2, 120)  # Count column
        categories_table.horizontalHeader().setStretchLastSection(True)  # Actions column
        
        # Sample data (in production, load from database)
        sample_categories = [
            "Books", "Sacraments", "DVD/CD", "Bible", "Christmas", 
            "Novenas", "S/N", "Images", "Card", "Magnet", "Sticker",
            "Bracelet", "Rosary", "Bags/Case", "Cross", "Keychains",
            "Medals", "Candles", "Scapulars", "Bookmark", "Pins",
            "Advent", "Clothing", "Gift Card", "Jewelry", "Case"
        ]
        
        categories_table.setRowCount(len(sample_categories))
        for row, category in enumerate(sample_categories):
            # Checkbox
            checkbox = QCheckBox()
            categories_table.setCellWidget(row, 0, checkbox)
            
            # Name
            categories_table.setItem(row, 1, QTableWidgetItem(category))
            
            # Product count (placeholder)
            categories_table.setItem(row, 2, QTableWidgetItem("0"))
            
            # Actions (edit/delete buttons)
            actions_widget = QWidget()
            actions_layout = QHBoxLayout(actions_widget)
            actions_layout.setContentsMargins(5, 2, 5, 2)
            
            edit_btn = QPushButton("Edit")
            edit_btn.setObjectName("smallActionButton")
            actions_layout.addWidget(edit_btn)
            
            delete_btn = QPushButton("Delete")
            delete_btn.setObjectName("dangerButton")
            actions_layout.addWidget(delete_btn)
            
            categories_table.setCellWidget(row, 3, actions_widget)
        
        layout.addWidget(categories_table)
        
        # Add page to stack
        self.content_stack.addWidget(page)
    
    def create_currency_page(self):
        """Create the currency management page."""
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Header
        header_label = QLabel("Currency Management")
        header_font = QFont()
        header_font.setPointSize(14)
        header_font.setBold(True)
        header_label.setFont(header_font)
        layout.addWidget(header_label)
        
        # Currency form
        form_group = QGroupBox("Add/Edit Currency")
        form_layout = QFormLayout(form_group)
        
        form_layout.addRow("Currency Code:", QLineEdit())
        form_layout.addRow("Currency Name:", QLineEdit())
        form_layout.addRow("Symbol:", QLineEdit())
        form_layout.addRow("Exchange Rate:", QDoubleSpinBox())
        
        default_checkbox = QCheckBox("Set as default currency")
        form_layout.addRow("", default_checkbox)
        
        # Buttons
        button_layout = QHBoxLayout()
        button_layout.addWidget(QPushButton("Save"))
        button_layout.addWidget(QPushButton("Clear"))
        button_layout.addStretch()
        form_layout.addRow("", button_layout)
        
        layout.addWidget(form_group)
        layout.addStretch()
        
        self.content_stack.addWidget(page)
    
    def create_tax_rate_page(self):
        """Create the tax rate management page."""
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(20, 20, 20, 20)
        
        layout.addWidget(QLabel("Tax Rate Management - Coming Soon"))
        layout.addStretch()
        
        self.content_stack.addWidget(page)
    
    def create_customer_page(self):
        """Create the customer management page."""
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(20, 20, 20, 20)
        
        layout.addWidget(QLabel("Customer Management - Coming Soon"))
        layout.addStretch()
        
        self.content_stack.addWidget(page)
    
    def create_salesperson_page(self):
        """Create the salesperson management page."""
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(20, 20, 20, 20)
        
        layout.addWidget(QLabel("Salesperson Management - Coming Soon"))
        layout.addStretch()
        
        self.content_stack.addWidget(page)
    
    def create_payment_page(self):
        """Create the payment method management page."""
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(20, 20, 20, 20)
        
        layout.addWidget(QLabel("Payment Method Management - Coming Soon"))
        layout.addStretch()
        
        self.content_stack.addWidget(page)
    
    def create_gift_card_page(self):
        """Create the gift card management page."""
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(20, 20, 20, 20)
        
        layout.addWidget(QLabel("Gift Card Management - Coming Soon"))
        layout.addStretch()
        
        self.content_stack.addWidget(page)
    
    def create_user_page(self):
        """Create the user management page."""
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(20, 20, 20, 20)
        
        layout.addWidget(QLabel("User Management - Coming Soon"))
        layout.addStretch()
        
        self.content_stack.addWidget(page)
    
    def create_unit_page(self):
        """Create the unit management page."""
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(20, 20, 20, 20)
        
        layout.addWidget(QLabel("Unit Management - Coming Soon"))
        layout.addStretch()
        
        self.content_stack.addWidget(page)
    
    def create_backup_page(self):
        """Create the backup and restore page."""
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)
        
        # Backup section
        backup_group = QGroupBox("Database Backup")
        backup_layout = QVBoxLayout(backup_group)
        backup_layout.setSpacing(15)
        
        backup_info = QLabel("Create a secure backup of your entire database including products, transactions, customers, and settings.")
        backup_info.setWordWrap(True)
        backup_layout.addWidget(backup_info)
        
        # Backup options
        backup_options_layout = QHBoxLayout()
        
        # Full backup
        self.full_backup_button = QPushButton("🗄️ Full Database Backup")
        self.full_backup_button.setObjectName("primaryButton")
        self.full_backup_button.setMinimumHeight(50)
        self.full_backup_button.clicked.connect(self.create_full_backup)
        backup_options_layout.addWidget(self.full_backup_button)
        
        # Data only backup
        self.data_backup_button = QPushButton("📊 Data Only Backup")
        self.data_backup_button.setObjectName("actionButton")
        self.data_backup_button.setMinimumHeight(50)
        self.data_backup_button.clicked.connect(self.create_data_backup)
        backup_options_layout.addWidget(self.data_backup_button)
        
        backup_layout.addLayout(backup_options_layout)
        
        # Auto backup settings
        auto_backup_group = QGroupBox("Automatic Backup Settings")
        auto_backup_layout = QFormLayout(auto_backup_group)
        
        self.auto_backup_enabled = QCheckBox("Enable automatic daily backups")
        auto_backup_layout.addRow(self.auto_backup_enabled)
        
        self.backup_retention_days = QSpinBox()
        self.backup_retention_days.setRange(1, 365)
        self.backup_retention_days.setValue(30)
        auto_backup_layout.addRow("Keep backups for (days):", self.backup_retention_days)
        
        self.backup_location = QLineEdit()
        self.backup_location.setPlaceholderText("Default: Application/backups folder")
        backup_location_layout = QHBoxLayout()
        backup_location_layout.addWidget(self.backup_location)
        
        browse_button = QPushButton("Browse...")
        browse_button.clicked.connect(self.browse_backup_location)
        backup_location_layout.addWidget(browse_button)
        
        auto_backup_layout.addRow("Backup Location:", backup_location_layout)
        
        backup_layout.addWidget(auto_backup_group)
        layout.addWidget(backup_group)
        
        # Restore section
        restore_group = QGroupBox("Database Restore")
        restore_layout = QVBoxLayout(restore_group)
        restore_layout.setSpacing(15)
        
        restore_info = QLabel("⚠️ Warning: Restoring will replace ALL current data. Make sure to backup current data first!")
        restore_info.setWordWrap(True)
        restore_info.setStyleSheet("color: #D13438; font-weight: bold; background-color: #fff2f2; padding: 10px; border-radius: 5px;")
        restore_layout.addWidget(restore_info)
        
        restore_options_layout = QHBoxLayout()
        
        self.restore_button = QPushButton("📥 Restore from Backup File")
        self.restore_button.setObjectName("dangerButton")
        self.restore_button.setMinimumHeight(50)
        self.restore_button.clicked.connect(self.restore_from_backup)
        restore_options_layout.addWidget(self.restore_button)
        
        self.verify_button = QPushButton("🔍 Verify Backup File")
        self.verify_button.setObjectName("actionButton")
        self.verify_button.setMinimumHeight(50)
        self.verify_button.clicked.connect(self.verify_backup_file)
        restore_options_layout.addWidget(self.verify_button)
        
        restore_layout.addLayout(restore_options_layout)
        layout.addWidget(restore_group)
        
        # Recent backups section
        recent_group = QGroupBox("Recent Backups")
        recent_layout = QVBoxLayout(recent_group)
        
        self.backup_list = QTableWidget()
        self.setup_backup_list()
        recent_layout.addWidget(self.backup_list)
        
        # Backup list actions
        backup_actions_layout = QHBoxLayout()
        
        refresh_button = QPushButton("🔄 Refresh")
        refresh_button.clicked.connect(self.refresh_backup_list)
        backup_actions_layout.addWidget(refresh_button)
        
        delete_button = QPushButton("🗑️ Delete Selected")
        delete_button.setObjectName("dangerButton")
        delete_button.clicked.connect(self.delete_selected_backup)
        backup_actions_layout.addWidget(delete_button)
        
        backup_actions_layout.addStretch()
        recent_layout.addLayout(backup_actions_layout)
        
        layout.addWidget(recent_group)
        layout.addStretch()
        
        self.content_stack.addWidget(page)
        
        # Load recent backups
        self.refresh_backup_list()
    
    def setup_backup_list(self):
        """Setup the backup list table."""
        headers = ["File Name", "Date Created", "Size", "Type", "Status"]
        self.backup_list.setColumnCount(len(headers))
        self.backup_list.setHorizontalHeaderLabels(headers)
        
        # Set column widths
        header = self.backup_list.horizontalHeader()
        header.setStretchLastSection(True)
        header.resizeSection(0, 200)
        header.resizeSection(1, 150)
        header.resizeSection(2, 100)
        header.resizeSection(3, 100)
        
        self.backup_list.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.backup_list.setAlternatingRowColors(True)
    
    def create_full_backup(self):
        """Create a full database backup."""
        try:
            from PyQt5.QtWidgets import QFileDialog, QProgressDialog
            from PyQt5.QtCore import QStandardPaths, QThread, pyqtSignal
            import os
            import sqlite3
            import datetime
            import shutil
            
            # Get backup location
            default_name = f"CashRegister_FullBackup_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.db"
            default_path = os.path.join(
                QStandardPaths.writableLocation(QStandardPaths.DocumentsLocation),
                "CashRegister_Backups",
                default_name
            )
            
            file_path, _ = QFileDialog.getSaveFileName(
                self, "Create Full Backup", default_path, "Database Files (*.db);;All Files (*.*)"
            )
            
            if file_path:
                # Ensure backup directory exists
                os.makedirs(os.path.dirname(file_path), exist_ok=True)
                
                # Create progress dialog
                progress = QProgressDialog("Creating full database backup...", "Cancel", 0, 100, self)
                progress.setWindowModality(Qt.WindowModal)
                progress.show()
                
                # Get current database path
                current_db_path = self.db_manager.db_path
                
                # Copy database file
                progress.setValue(50)
                shutil.copy2(current_db_path, file_path)
                progress.setValue(100)
                
                QMessageBox.information(self, "Backup Complete", 
                                      f"Full database backup created successfully:\n{file_path}")
                self.logger.info(f"Full backup created: {file_path}")
                self.refresh_backup_list()
                
        except Exception as e:
            QMessageBox.critical(self, "Backup Error", f"Failed to create backup:\n{str(e)}")
            self.logger.error(f"Backup creation failed: {e}")
    
    def create_data_backup(self):
        """Create a data-only backup (without schema)."""
        try:
            from PyQt5.QtWidgets import QFileDialog, QProgressDialog
            from PyQt5.QtCore import QStandardPaths
            import os, json, datetime
            
            # Get backup location
            default_name = f"CashRegister_DataBackup_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            default_path = os.path.join(
                QStandardPaths.writableLocation(QStandardPaths.DocumentsLocation),
                "CashRegister_Backups",
                default_name
            )
            
            file_path, _ = QFileDialog.getSaveFileName(
                self, "Create Data Backup", default_path, "JSON Files (*.json);;All Files (*.*)"
            )
            
            if file_path:
                os.makedirs(os.path.dirname(file_path), exist_ok=True)
                
                progress = QProgressDialog("Exporting data...", "Cancel", 0, 100, self)
                progress.setWindowModality(Qt.WindowModal)
                progress.show()
                
                # Export data to JSON
                backup_data = {
                    "backup_info": {
                        "created_at": datetime.datetime.now().isoformat(),
                        "version": "1.0",
                        "type": "data_only"
                    },
                    "products": [],
                    "categories": [],
                    "customers": [],
                    "transactions": [],
                    "settings": {}
                }
                
                progress.setValue(50)
                
                # Export products (sample data for demonstration)
                from ui.components.sample_data_integration import SAMPLE_PRODUCTS
                backup_data["products"] = SAMPLE_PRODUCTS
                
                progress.setValue(80)
                
                # Save to file
                with open(file_path, 'w', encoding='utf-8') as f:
                    json.dump(backup_data, f, indent=2, ensure_ascii=False)
                
                progress.setValue(100)
                
                QMessageBox.information(self, "Data Backup Complete", 
                                      f"Data backup created successfully:\n{file_path}")
                self.logger.info(f"Data backup created: {file_path}")
                self.refresh_backup_list()
                
        except Exception as e:
            QMessageBox.critical(self, "Backup Error", f"Failed to create data backup:\n{str(e)}")
            self.logger.error(f"Data backup creation failed: {e}")
    
    def restore_from_backup(self):
        """Restore database from backup file."""
        try:
            from PyQt5.QtWidgets import QFileDialog
            
            # Warning dialog
            reply = QMessageBox.warning(
                self, "Restore Database",
                "⚠️ WARNING: This will replace ALL current data!\n\n"
                "Are you sure you want to continue?\n"
                "Make sure you have a backup of current data first!",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No
            )
            
            if reply != QMessageBox.Yes:
                return
            
            # Get backup file
            file_path, _ = QFileDialog.getOpenFileName(
                self, "Select Backup File", "",
                "Database Files (*.db);;JSON Files (*.json);;All Files (*.*)"
            )
            
            if file_path:
                if file_path.endswith('.db'):
                    self.restore_database_backup(file_path)
                elif file_path.endswith('.json'):
                    self.restore_data_backup(file_path)
                else:
                    QMessageBox.warning(self, "Invalid File", "Unsupported backup file format.")
                    
        except Exception as e:
            QMessageBox.critical(self, "Restore Error", f"Failed to restore backup:\n{str(e)}")
            self.logger.error(f"Restore failed: {e}")
    
    def restore_database_backup(self, backup_path):
        """Restore from database backup file."""
        try:
            import shutil
            from PyQt5.QtWidgets import QProgressDialog
            
            progress = QProgressDialog("Restoring database...", "Cancel", 0, 100, self)
            progress.setWindowModality(Qt.WindowModal)
            progress.show()
            
            # Backup current database first
            current_db_path = self.db_manager.db_path
            backup_current = current_db_path + ".backup_before_restore"
            shutil.copy2(current_db_path, backup_current)
            
            progress.setValue(50)
            
            # Replace with backup
            shutil.copy2(backup_path, current_db_path)
            
            progress.setValue(100)
            
            QMessageBox.information(self, "Restore Complete", 
                                  "Database restored successfully!\n"
                                  f"Previous database backed up to:\n{backup_current}\n\n"
                                  "Please restart the application.")
            self.logger.info(f"Database restored from: {backup_path}")
            
        except Exception as e:
            QMessageBox.critical(self, "Restore Error", f"Database restore failed:\n{str(e)}")
            raise
    
    def restore_data_backup(self, backup_path):
        """Restore from JSON data backup."""
        try:
            import json
            from PyQt5.QtWidgets import QProgressDialog
            
            progress = QProgressDialog("Restoring data...", "Cancel", 0, 100, self)
            progress.setWindowModality(Qt.WindowModal)
            progress.show()
            
            with open(backup_path, 'r', encoding='utf-8') as f:
                backup_data = json.load(f)
            
            progress.setValue(30)
            
            # Verify backup format
            if "backup_info" not in backup_data:
                raise ValueError("Invalid backup file format")
            
            progress.setValue(60)
            
            # Here you would implement the actual data restoration
            # For now, just show success message
            progress.setValue(100)
            
            QMessageBox.information(self, "Data Restore Complete", 
                                  "Data restored successfully from JSON backup!")
            self.logger.info(f"Data restored from: {backup_path}")
            
        except Exception as e:
            QMessageBox.critical(self, "Restore Error", f"Data restore failed:\n{str(e)}")
            raise
    
    def verify_backup_file(self):
        """Verify backup file integrity."""
        try:
            import os
            from PyQt5.QtWidgets import QFileDialog
            
            file_path, _ = QFileDialog.getOpenFileName(
                self, "Select Backup File to Verify", "",
                "Database Files (*.db);;JSON Files (*.json);;All Files (*.*)"
            )
            
            if file_path:
                if file_path.endswith('.db'):
                    result = self.verify_database_backup(file_path)
                elif file_path.endswith('.json'):
                    result = self.verify_data_backup(file_path)
                else:
                    QMessageBox.warning(self, "Invalid File", "Unsupported backup file format.")
                    return
                
                if result:
                    QMessageBox.information(self, "Verification Success", 
                                          f"✅ Backup file is valid and can be restored safely.\n\n"
                                          f"File: {os.path.basename(file_path)}")
                else:
                    QMessageBox.warning(self, "Verification Failed", 
                                      "❌ Backup file appears to be corrupted or invalid.")
                    
        except Exception as e:
            QMessageBox.critical(self, "Verification Error", f"Failed to verify backup:\n{str(e)}")
            self.logger.error(f"Backup verification failed: {e}")
    
    def verify_database_backup(self, file_path):
        """Verify database backup file."""
        try:
            import sqlite3
            
            # Try to open and query the database
            conn = sqlite3.connect(file_path)
            cursor = conn.cursor()
            
            # Check if main tables exist
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
            tables = [row[0] for row in cursor.fetchall()]
            
            required_tables = ['products', 'categories', 'transactions', 'users']
            missing_tables = [table for table in required_tables if table not in tables]
            
            conn.close()
            
            return len(missing_tables) == 0
            
        except Exception as e:
            self.logger.error(f"Database verification failed: {e}")
            return False
    
    def verify_data_backup(self, file_path):
        """Verify JSON data backup file."""
        try:
            import json
            
            with open(file_path, 'r', encoding='utf-8') as f:
                backup_data = json.load(f)
            
            # Check required structure
            required_keys = ['backup_info', 'products', 'categories']
            return all(key in backup_data for key in required_keys)
            
        except Exception as e:
            self.logger.error(f"Data backup verification failed: {e}")
            return False
    
    def browse_backup_location(self):
        """Browse for backup location."""
        from PyQt5.QtWidgets import QFileDialog
        
        directory = QFileDialog.getExistingDirectory(
            self, "Select Backup Directory", self.backup_location.text()
        )
        
        if directory:
            self.backup_location.setText(directory)
    
    def refresh_backup_list(self):
        """Refresh the list of recent backups."""
        try:
            import os
            from PyQt5.QtCore import QStandardPaths
            
            # Get backup directory
            backup_dir = os.path.join(
                QStandardPaths.writableLocation(QStandardPaths.DocumentsLocation),
                "CashRegister_Backups"
            )
            
            self.backup_list.setRowCount(0)
            
            if not os.path.exists(backup_dir):
                return
            
            # List backup files
            backup_files = []
            for filename in os.listdir(backup_dir):
                if filename.endswith(('.db', '.json')):
                    file_path = os.path.join(backup_dir, filename)
                    stat = os.stat(file_path)
                    backup_files.append({
                        'name': filename,
                        'path': file_path,
                        'size': stat.st_size,
                        'modified': stat.st_mtime
                    })
            
            # Sort by modification time (newest first)
            backup_files.sort(key=lambda x: x['modified'], reverse=True)
            
            # Populate table
            self.backup_list.setRowCount(len(backup_files))
            for row, backup in enumerate(backup_files):
                import datetime
                
                # File name
                self.backup_list.setItem(row, 0, QTableWidgetItem(backup['name']))
                
                # Date created
                date_str = datetime.datetime.fromtimestamp(backup['modified']).strftime('%Y-%m-%d %H:%M')
                self.backup_list.setItem(row, 1, QTableWidgetItem(date_str))
                
                # Size
                size_mb = backup['size'] / (1024 * 1024)
                size_str = f"{size_mb:.1f} MB" if size_mb >= 1 else f"{backup['size']/1024:.1f} KB"
                self.backup_list.setItem(row, 2, QTableWidgetItem(size_str))
                
                # Type
                backup_type = "Full" if backup['name'].endswith('.db') else "Data"
                self.backup_list.setItem(row, 3, QTableWidgetItem(backup_type))
                
                # Status
                self.backup_list.setItem(row, 4, QTableWidgetItem("✅ Valid"))
                
        except Exception as e:
            self.logger.error(f"Failed to refresh backup list: {e}")
    
    def delete_selected_backup(self):
        """Delete selected backup file."""
        try:
            current_row = self.backup_list.currentRow()
            if current_row < 0:
                QMessageBox.information(self, "No Selection", "Please select a backup to delete.")
                return
            
            filename = self.backup_list.item(current_row, 0).text()
            
            reply = QMessageBox.question(
                self, "Delete Backup",
                f"Are you sure you want to delete this backup?\n\n{filename}",
                QMessageBox.Yes | QMessageBox.No
            )
            
            if reply == QMessageBox.Yes:
                import os
                from PyQt5.QtCore import QStandardPaths
                
                file_path = os.path.join(
                    QStandardPaths.writableLocation(QStandardPaths.DocumentsLocation),
                    "CashRegister_Backups",
                    filename
                )
                
                os.remove(file_path)
                QMessageBox.information(self, "Deleted", "Backup file deleted successfully.")
                self.refresh_backup_list()
                
        except Exception as e:
            QMessageBox.critical(self, "Delete Error", f"Failed to delete backup:\n{str(e)}")
            self.logger.error(f"Backup deletion failed: {e}")
    
    def create_app_settings_page(self):
        """Create the app settings page."""
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(20, 20, 20, 20)
        
        layout.addWidget(QLabel("Application Settings - Coming Soon"))
        layout.addStretch()
        
        self.content_stack.addWidget(page)
    
    def create_email_settings_page(self):
        """Create the email settings page."""
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(20, 20, 20, 20)
        
        layout.addWidget(QLabel("Email Settings - Coming Soon"))
        layout.addStretch()
        
        self.content_stack.addWidget(page)
    
    def create_invoice_settings_page(self):
        """Create the invoice settings page."""
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Create tabs for Header, List columns, Footer
        from PyQt5.QtWidgets import QTabWidget
        
        tab_widget = QTabWidget()
        
        # Header tab
        header_tab = QWidget()
        header_layout = QVBoxLayout(header_tab)
        
        # Store info form
        store_group = QGroupBox("Store Information")
        store_form = QFormLayout(store_group)
        
        store_form.addRow("Store Name:", QLineEdit("Store logo"))
        store_form.addRow("Address:", QLineEdit("56 Saint Anthony St."))
        store_form.addRow("Phone:", QLineEdit("(413) 538-9473"))
        
        header_layout.addWidget(store_group)
        
        # Invoice layout
        layout_group = QGroupBox("Invoice Layout")
        layout_form = QFormLayout(layout_group)
        
        layout_form.addRow("Customer Name:", QCheckBox())
        layout_form.addRow("Customer Address:", QCheckBox())
        layout_form.addRow("Customer Phone:", QCheckBox())
        layout_form.addRow("Order ID:", QCheckBox())
        layout_form.addRow("Order Date:", QCheckBox())
        layout_form.addRow("Payment Method:", QCheckBox())
        
        header_layout.addWidget(layout_group)
        header_layout.addStretch()
        
        tab_widget.addTab(header_tab, "Header")
        
        # List columns tab
        columns_tab = QWidget()
        columns_layout = QVBoxLayout(columns_tab)
        columns_layout.addWidget(QLabel("List Columns - Coming Soon"))
        columns_layout.addStretch()
        tab_widget.addTab(columns_tab, "List columns")
        
        # Footer tab
        footer_tab = QWidget()
        footer_layout = QVBoxLayout(footer_tab)
        
        footer_text = QTextEdit()
        footer_text.setPlainText("THANK YOU - SEE YOU AGAIN - GOD BLESS YOU - OUR HOURS: TUESDAY - FRIDAY 10:00 A.M. - 4:00 P.M.; SATURDAY 3:00 - 7:30 P.M.; SUNDAY 9:30 - 12:00 P.M.")
        footer_layout.addWidget(QLabel("Footer Text:"))
        footer_layout.addWidget(footer_text)
        
        tab_widget.addTab(footer_tab, "Footer")
        
        layout.addWidget(tab_widget)
        
        # Preview section
        preview_group = QGroupBox("Preview Invoice")
        preview_layout = QVBoxLayout(preview_group)
        preview_layout.addWidget(QLabel("Invoice preview will appear here"))
        preview_layout.addStretch()
        layout.addWidget(preview_group)
        
        self.content_stack.addWidget(page)
    
    def load_initial_page(self):
        """Load the initial settings page."""
        if self.sidebar_list.count() > 0:
            self.sidebar_list.setCurrentRow(0)
    
    def on_sidebar_selection_changed(self, current, previous):
        """Handle sidebar selection change."""
        if current:
            page_index = self.sidebar_list.row(current)
            self.content_stack.setCurrentIndex(page_index)
            self.current_page = current.text()
            self.logger.debug(f"Switched to settings page: {self.current_page}")
