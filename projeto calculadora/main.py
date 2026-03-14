import sys
import ctypes

from main_window import MainWindow
from display import Display
from buttons import ButtonsGrid
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication
from variables import WINDOW_ICON_PATH


if __name__ == '__main__':
    myappid = 'meu_curso_python.calculadora.versao_1'
    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)
    # Criando a aplicação
    app = QApplication(sys.argv)
    window = MainWindow()

    # ADICIONANDO O DISPLAY
    display = Display()
    window.addWidgetToVLayout(display)
    window.display = display

    # ADICIONANDO A GRADE DE BOTÕES
    buttons_grid = ButtonsGrid(display)
    window.addLayoutToVLayout(buttons_grid)
    window.buttons_grid = buttons_grid

    # CONFIGURAÇÕES FINAIS E EXECUÇÃO
    # Definação do ícone
    icon = QIcon(str(WINDOW_ICON_PATH))
    window.setWindowIcon(icon)
    app.setWindowIcon(icon)

    # Ajusta o tamanho, mostra a janela e executa
    window.adjustFixedSize()
    window.show()
    app.exec()
