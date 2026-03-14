from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel


class Info(QLabel):
    def __init__(self, text='', parent=None):
        super().__init__(text, parent)
        self.configStyle()

    def configStyle(self):
        self.setStyleSheet(
            'font-size: 18px; color: #757575; font-weight: 500;')
        self.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.setMinimumHeight(30)
