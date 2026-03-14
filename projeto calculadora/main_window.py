from PySide6.QtCore import Qt
from PySide6.QtWidgets import QMainWindow, QVBoxLayout, QWidget
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from display import Display
    from buttons import ButtonsGrid


class MainWindow(QMainWindow):
    def __init__(self, parent: QWidget | None = None, *args, **kwargs) -> None:
        super().__init__(parent, *args, **kwargs)

        # Configurando o layout básico
        self.cw = QWidget()
        self.v_layout = QVBoxLayout()
        self.cw.setLayout(self.v_layout)
        self.setCentralWidget(self.cw)
        self.setWindowTitle('Calculadora')
        self.display: 'Display | None' = None
        self.buttons_grid: 'ButtonsGrid | None' = None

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

        # ESC -> Limpa tudo
        if key == Qt.Key.Key_Escape:
            self.display.clear()

        # ENTER ou RETURN -> Calcula o resultado
        elif key in (Qt.Key.Key_Enter, Qt.Key.Key_Return):
            self.buttons_grid._eq()

        # BACKSPACE -> Apaga um caractere
        elif key == Qt.Key.Key_Backspace:
            self.display.backspace()

        # NÚMEROS E OPERADORES -> Insere no visor
        elif text in '0123456789/*-+.^':
            self.display.insert(text)

        # Converte vírgula do teclado numérico em ponto
        elif text == ',':
            self.display.insert('.')

        return super().keyPressEvent(event)
