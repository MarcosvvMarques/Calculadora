from PySide6.QtCore import Qt
from PySide6.QtWidgets import QMainWindow, QVBoxLayout, QWidget


class MainWindow(QMainWindow):
    def __init__(self, parent: QWidget | None = None, *args, **kwargs) -> None:
        super().__init__(parent, *args, **kwargs)

        self.cw = QWidget()
        self.v_layout = QVBoxLayout()
        self.cw.setLayout(self.v_layout)
        self.setCentralWidget(self.cw)
        self.setWindowTitle('Calculadora')

        # Declarando para o VS Code não marcar vermelho
        self.display = None
        self.buttons_grid = None

    def adjustFixedSize(self):
        self.adjustSize()
        self.setFixedSize(self.width(), self.height())

    def addWidgetToVLayout(self, widget: QWidget):
        self.v_layout.addWidget(widget)

    def addLayoutToVLayout(self, layout):
        self.v_layout.addLayout(layout)

    def keyPressEvent(self, event):
        key = event.key()
        text = event.text()

        if not self.display or not self.buttons_grid:
            return super().keyPressEvent(event)

        if key == Qt.Key.Key_Escape:
            self.display.clear()
        elif key in (Qt.Key.Key_Enter, Qt.Key.Key_Return):
            self.buttons_grid._eq()
        elif key == Qt.Key.Key_Backspace:
            self.display.backspace()
        elif text in '0123456789/*-+.^':
            self.display.insert(text)
        elif text == ',':
            self.display.insert('.')

        return super().keyPressEvent(event)
