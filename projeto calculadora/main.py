import sys
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication
from main_window import MainWindow
from display import Display
from info import Info
from buttons import ButtonsGrid
from variables import WINDOW_ICON_PATH
import ctypes

if __name__ == '__main__':
    # Fix para ícone no Windows
    myappid = 'curso.python.calc.1.0'
    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)

    app = QApplication(sys.argv)
    window = MainWindow()

    info = Info('')
    window.addWidgetToVLayout(info)

    # Criando o display e adicionamos na janela
    display = Display()
    window.addWidgetToVLayout(display)
    window.display = display  # type: ignore

    # Criando a grade e adicionando na janela
    buttons_grid = ButtonsGrid(display, info)
    window.addLayoutToVLayout(buttons_grid)
    window.buttons_grid = buttons_grid  # type: ignore

    # Configurações finais e exibição
    icon = QIcon(str(WINDOW_ICON_PATH))
    window.setWindowIcon(icon)
    app.setWindowIcon(icon)

    window.adjustFixedSize()
    window.show()
    app.exec()
