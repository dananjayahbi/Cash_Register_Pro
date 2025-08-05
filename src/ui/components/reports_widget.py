"""
Reports Widget

This module contains the reports interface widget for generating business reports.
"""

import logging
from typing import Dict, Any
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                           QPushButton, QTableWidget, QTableWidgetItem,
                           QTabWidget, QFrame, QComboBox, QDateEdit,
                           QLineEdit, QSpinBox, QHeaderView)
from PyQt5.QtCore import Qt, QDate
from PyQt5.QtGui import QFont


class ReportsWidget(QWidget):
    """Reports widget for generating and viewing business reports."""
    
    def __init__(self, user_data: Dict[str, Any]):
        super().__init__()
        self.logger = logging.getLogger(__name__)
        self.user_data = user_data
        
        self.setup_ui()
        self.connect_signals()
    
    def setup_ui(self):
        """Set up the reports interface."""
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(10, 10, 10, 10)
        main_layout.setSpacing(10)
        
        # Title and controls
        header_layout = QHBoxLayout()
        
        title_label = QLabel("Reports")
        title_font = QFont()
        title_font.setPointSize(18)
        title_font.setBold(True)
        title_label.setFont(title_font)
        header_layout.addWidget(title_label)
        
        header_layout.addStretch()
        
        # Export buttons
        self.export_pdf_button = QPushButton("Export PDF")
        self.export_pdf_button.setObjectName("actionButton")
        header_layout.addWidget(self.export_pdf_button)
        
        self.export_csv_button = QPushButton("Export CSV")
        self.export_csv_button.setObjectName("actionButton")
        header_layout.addWidget(self.export_csv_button)
        
        self.print_button = QPushButton("Print")
        self.print_button.setObjectName("actionButton")
        header_layout.addWidget(self.print_button)
        
        main_layout.addLayout(header_layout)
        
        # Report tabs
        self.report_tabs = QTabWidget()
        self.setup_report_tabs()
        main_layout.addWidget(self.report_tabs)
    
    def setup_report_tabs(self):
        """Set up report tabs."""
        # All transactions tab
        all_tab = self.create_all_reports_tab()
        self.report_tabs.addTab(all_tab, "ALL")
        
        # Customer reports
        customer_tab = self.create_customer_reports_tab()
        self.report_tabs.addTab(customer_tab, "CUSTOMERS")
        
        # Payment reports
        payment_tab = self.create_payment_reports_tab()
        self.report_tabs.addTab(payment_tab, "PAYMENTS")
        
        # Salesperson reports
        sales_tab = self.create_salesperson_reports_tab()
        self.report_tabs.addTab(sales_tab, "SALESPERSONS")
        
        # Product reports
        product_tab = self.create_product_reports_tab()
        self.report_tabs.addTab(product_tab, "PRODUCTS")
    
    def create_all_reports_tab(self):
        """Create the all reports tab."""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        # Filters panel
        filters_frame = self.create_filters_panel()
        layout.addWidget(filters_frame)
        
        # Reports table
        self.reports_table = QTableWidget()
        self.setup_reports_table()
        layout.addWidget(self.reports_table)
        
        # Summary panel
        summary_frame = self.create_summary_panel()
        layout.addWidget(summary_frame)
        
        return widget
    
    def create_filters_panel(self):
        """Create the filters panel."""
        frame = QFrame()
        frame.setObjectName("filtersFrame")
        layout = QVBoxLayout(frame)
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(10)
        
        # Date filters
        date_layout = QHBoxLayout()
        
        date_layout.addWidget(QLabel("From:"))
        self.from_date = QDateEdit()
        self.from_date.setDate(QDate.currentDate().addDays(-30))
        self.from_date.setCalendarPopup(True)
        date_layout.addWidget(self.from_date)
        
        date_layout.addWidget(QLabel("To:"))
        self.to_date = QDateEdit()
        self.to_date.setDate(QDate.currentDate())
        self.to_date.setCalendarPopup(True)
        date_layout.addWidget(self.to_date)
        
        date_layout.addStretch()
        
        # Search
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search transactions...")
        self.search_input.setMaximumWidth(200)
        date_layout.addWidget(self.search_input)
        
        # Filter button
        self.filter_button = QPushButton("Apply Filter")
        self.filter_button.setObjectName("primaryButton")
        date_layout.addWidget(self.filter_button)
        
        layout.addLayout(date_layout)
        
        # Quick filters
        quick_layout = QHBoxLayout()
        
        self.today_button = QPushButton("Today")
        self.today_button.setObjectName("quickFilterButton")
        quick_layout.addWidget(self.today_button)
        
        self.week_button = QPushButton("This Week")
        self.week_button.setObjectName("quickFilterButton")
        quick_layout.addWidget(self.week_button)
        
        self.month_button = QPushButton("This Month")
        self.month_button.setObjectName("quickFilterButton")
        quick_layout.addWidget(self.month_button)
        
        quick_layout.addStretch()
        
        layout.addLayout(quick_layout)
        
        return frame
    
    def setup_reports_table(self):
        """Set up the reports table."""
        headers = ["Customer", "Qty", "Order date", "Salesperson", "Payment method", 
                  "Discount", "Total discount", "Total tax", "Total amount", "Cash return", "Detail"]
        
        self.reports_table.setColumnCount(len(headers))
        self.reports_table.setHorizontalHeaderLabels(headers)
        
        # Set column widths
        header = self.reports_table.horizontalHeader()
        header.setStretchLastSection(True)
        
        # Sample data (in real app, this would come from database)
        sample_data = [
            ["2", "11/29/2020 10:13 PM", "Fr. Jack", "Debit Card", "0.00%", "$0.00", "$0.00", "$10.00", "$0.00"],
            ["1", "11/29/2020 10:02 PM", "Fr. Jack", "Cash", "0.00%", "$0.00", "$0.00", "$27.00", "$0.00"],
            ["6", "11/29/2020 9:52 PM", "Fr. Jack", "Cash", "0.00%", "$0.00", "$0.00", "$18.00", "$0.00"],
        ]
        
        self.reports_table.setRowCount(len(sample_data))
        for row, data in enumerate(sample_data):
            for col, value in enumerate(data):
                self.reports_table.setItem(row, col, QTableWidgetItem(str(value)))
    
    def create_summary_panel(self):
        """Create the summary panel."""
        frame = QFrame()
        frame.setObjectName("summaryFrame")
        layout = QHBoxLayout(frame)
        layout.setContentsMargins(15, 10, 15, 10)
        
        # Summary labels
        layout.addWidget(QLabel("Quantity: "))
        layout.addWidget(QLabel("218"))
        layout.addStretch()
        
        layout.addWidget(QLabel("Tax: "))
        layout.addWidget(QLabel("$0.00"))
        layout.addStretch()
        
        layout.addWidget(QLabel("Discount: "))
        layout.addWidget(QLabel("$0.00"))
        layout.addStretch()
        
        layout.addWidget(QLabel("Total: "))
        total_label = QLabel("$1,531.84")
        total_label.setStyleSheet("font-weight: bold; color: #0078D4;")
        layout.addWidget(total_label)
        layout.addStretch()
        
        layout.addWidget(QLabel("Cash return: "))
        layout.addWidget(QLabel("$0.00"))
        
        return frame
    
    def create_customer_reports_tab(self):
        """Create customer reports tab."""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        layout.addWidget(QLabel("Customer Reports - Coming Soon"))
        
        return widget
    
    def create_payment_reports_tab(self):
        """Create payment reports tab."""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        layout.addWidget(QLabel("Payment Reports - Coming Soon"))
        
        return widget
    
    def create_salesperson_reports_tab(self):
        """Create salesperson reports tab."""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        layout.addWidget(QLabel("Salesperson Reports - Coming Soon"))
        
        return widget
    
    def create_product_reports_tab(self):
        """Create product reports tab."""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        layout.addWidget(QLabel("Product Reports - Coming Soon"))
        
        return widget
    
    def connect_signals(self):
        """Connect signals and slots."""
        # Filter buttons
        self.filter_button.clicked.connect(self.apply_filters)
        self.today_button.clicked.connect(self.filter_today)
        self.week_button.clicked.connect(self.filter_this_week)
        self.month_button.clicked.connect(self.filter_this_month)
        
        # Export buttons
        self.export_pdf_button.clicked.connect(self.export_to_pdf)
        self.export_csv_button.clicked.connect(self.export_to_csv)
        self.print_button.clicked.connect(self.print_report)
    
    def apply_filters(self):
        """Apply the selected filters."""
        self.logger.info("Applying filters to reports")
    
    def filter_today(self):
        """Filter reports for today."""
        today = QDate.currentDate()
        self.from_date.setDate(today)
        self.to_date.setDate(today)
        self.apply_filters()
    
    def filter_this_week(self):
        """Filter reports for this week."""
        today = QDate.currentDate()
        week_start = today.addDays(-today.dayOfWeek() + 1)
        self.from_date.setDate(week_start)
        self.to_date.setDate(today)
        self.apply_filters()
    
    def filter_this_month(self):
        """Filter reports for this month."""
        today = QDate.currentDate()
        month_start = QDate(today.year(), today.month(), 1)
        self.from_date.setDate(month_start)
        self.to_date.setDate(today)
        self.apply_filters()
    
    def export_to_pdf(self):
        """Export report to PDF."""
        try:
            from PyQt5.QtPrintSupport import QPrinter, QPrintDialog
            from PyQt5.QtWidgets import QFileDialog, QMessageBox
            from PyQt5.QtCore import QStandardPaths
            import os
            
            # Get save location
            default_path = os.path.join(
                QStandardPaths.writableLocation(QStandardPaths.DocumentsLocation),
                f"report_{QDate.currentDate().toString('yyyy-MM-dd')}.pdf"
            )
            
            file_path, _ = QFileDialog.getSaveFileName(
                self, "Export to PDF", default_path, "PDF Files (*.pdf)"
            )
            
            if file_path:
                printer = QPrinter(QPrinter.PrinterResolution)
                printer.setOutputFormat(QPrinter.PdfFormat)
                printer.setOutputFileName(file_path)
                printer.setPageSize(QPrinter.A4)
                
                # Create a simple HTML report
                html_content = self.generate_html_report()
                
                from PyQt5.QtTextDocument import QTextDocument
                document = QTextDocument()
                document.setHtml(html_content)
                document.print_(printer)
                
                QMessageBox.information(self, "Export Successful", 
                                      f"Report exported to:\n{file_path}")
                self.logger.info(f"Report exported to PDF: {file_path}")
                
        except Exception as e:
            QMessageBox.critical(self, "Export Error", f"Failed to export PDF:\n{str(e)}")
            self.logger.error(f"PDF export failed: {e}")
    
    def export_to_csv(self):
        """Export report to CSV."""
        try:
            from PyQt5.QtWidgets import QFileDialog, QMessageBox
            from PyQt5.QtCore import QStandardPaths
            import csv
            import os
            
            # Get save location
            default_path = os.path.join(
                QStandardPaths.writableLocation(QStandardPaths.DocumentsLocation),
                f"report_{QDate.currentDate().toString('yyyy-MM-dd')}.csv"
            )
            
            file_path, _ = QFileDialog.getSaveFileName(
                self, "Export to CSV", default_path, "CSV Files (*.csv)"
            )
            
            if file_path:
                # Get table data
                table_data = self.get_table_data()
                
                with open(file_path, 'w', newline='', encoding='utf-8') as csvfile:
                    writer = csv.writer(csvfile)
                    
                    # Write headers
                    headers = []
                    for col in range(self.reports_table.columnCount()):
                        headers.append(self.reports_table.horizontalHeaderItem(col).text())
                    writer.writerow(headers)
                    
                    # Write data
                    for row_data in table_data:
                        writer.writerow(row_data)
                
                QMessageBox.information(self, "Export Successful", 
                                      f"Report exported to:\n{file_path}")
                self.logger.info(f"Report exported to CSV: {file_path}")
                
        except Exception as e:
            QMessageBox.critical(self, "Export Error", f"Failed to export CSV:\n{str(e)}")
            self.logger.error(f"CSV export failed: {e}")
    
    def print_report(self):
        """Print the report."""
        try:
            from PyQt5.QtPrintSupport import QPrinter, QPrintDialog
            from PyQt5.QtWidgets import QMessageBox
            
            printer = QPrinter(QPrinter.PrinterResolution)
            dialog = QPrintDialog(printer, self)
            
            if dialog.exec_() == QPrintDialog.Accepted:
                # Create HTML report for printing
                html_content = self.generate_html_report()
                
                from PyQt5.QtTextDocument import QTextDocument
                document = QTextDocument()
                document.setHtml(html_content)
                document.print_(printer)
                
                QMessageBox.information(self, "Print Successful", "Report sent to printer.")
                self.logger.info("Report printed successfully")
                
        except Exception as e:
            QMessageBox.critical(self, "Print Error", f"Failed to print:\n{str(e)}")
            self.logger.error(f"Print failed: {e}")
    
    def generate_html_report(self):
        """Generate HTML content for the report."""
        html = """
        <html>
        <head>
            <style>
                body { font-family: Arial, sans-serif; margin: 20px; }
                h1 { color: #0078D4; text-align: center; }
                table { width: 100%; border-collapse: collapse; margin-top: 20px; }
                th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
                th { background-color: #f2f2f2; font-weight: bold; }
                .summary { background-color: #f9f9f9; padding: 15px; margin: 20px 0; }
            </style>
        </head>
        <body>
            <h1>Sales Report</h1>
            <div class="summary">
                <h3>Report Summary</h3>
                <p><strong>Date Range:</strong> {date_range}</p>
                <p><strong>Total Transactions:</strong> {total_transactions}</p>
                <p><strong>Total Revenue:</strong> ${total_revenue:.2f}</p>
            </div>
            <table>
                <thead>
                    <tr>
                        {headers}
                    </tr>
                </thead>
                <tbody>
                    {rows}
                </tbody>
            </table>
        </body>
        </html>
        """.format(
            date_range=f"{self.from_date.date().toString('yyyy-MM-dd')} to {self.to_date.date().toString('yyyy-MM-dd')}",
            total_transactions=self.reports_table.rowCount(),
            total_revenue=1234.56,  # Replace with actual calculation
            headers=self.get_table_headers_html(),
            rows=self.get_table_rows_html()
        )
        return html
    
    def get_table_headers_html(self):
        """Get table headers as HTML."""
        headers = []
        for col in range(self.reports_table.columnCount()):
            header_item = self.reports_table.horizontalHeaderItem(col)
            if header_item:
                headers.append(f"<th>{header_item.text()}</th>")
        return "".join(headers)
    
    def get_table_rows_html(self):
        """Get table rows as HTML."""
        rows = []
        for row in range(self.reports_table.rowCount()):
            row_cells = []
            for col in range(self.reports_table.columnCount()):
                item = self.reports_table.item(row, col)
                cell_text = item.text() if item else ""
                row_cells.append(f"<td>{cell_text}</td>")
            rows.append(f"<tr>{''.join(row_cells)}</tr>")
        return "".join(rows)
    
    def get_table_data(self):
        """Get table data as list of lists."""
        data = []
        for row in range(self.reports_table.rowCount()):
            row_data = []
            for col in range(self.reports_table.columnCount()):
                item = self.reports_table.item(row, col)
                row_data.append(item.text() if item else "")
            data.append(row_data)
        return data
