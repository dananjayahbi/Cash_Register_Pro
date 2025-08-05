"""
Statistics Widget - Placeholder
"""

from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel
from typing import Dict, Any

class StatisticsWidget(QWidget):
    def __init__(self, user_data: Dict[str, Any]):
        super().__init__()
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Statistics - Coming Soon"))
