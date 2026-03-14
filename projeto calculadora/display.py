from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLineEdit


class Display(QLineEdit):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.configStyle()

    def configStyle(self):
        # Estilização do visor
        self.setStyleSheet(
            'font-size: 40px; border: none; background: transparent;')
        self.setMinimumHeight(80)
        self.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.setTextMargins(10, 10, 10, 10)
