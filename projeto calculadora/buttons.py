from PySide6.QtWidgets import QPushButton, QGridLayout
from variables import (PRIMARY_COLOR, SPECIAL_OP_COLOR, WHITE,
                       ORANGE_COLOR)


class Button(QPushButton):
    def __init__(self, text, parent=None):
        super().__init__(text, parent)
        self.configStyle()

    def configStyle(self):
        # Estilo base para todos os botões
        self.setStyleSheet(f"""
            QPushButton {{
                font-size: 25px;
                padding: 15px;
                background-color: {WHITE};
                border: 1px solid #cccccc;
                border-radius: 5px;
            }}
            QPushButton:hover {{
                background-color: #f9f9f9;
            }}
            QPushButton:pressed {{
                background-color: #e0e0e0;
            }}
        """)
        self.setMinimumSize(50, 50)


class ButtonsGrid(QGridLayout):
    def __init__(self, display, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.display = display
        self._grid_mask = [
            ['C', '◀', '^', '/'],
            ['7', '8', '9', '*'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['',  '0', '.', '='],
        ]
        self._makeGrid()

    def _makeGrid(self):
        for i, row in enumerate(self._grid_mask):
            for j, button_text in enumerate(row):
                if button_text == '':
                    continue

                button = Button(button_text)

                # APLICAÇÃO DAS CORES
                if button_text in '/*-+^':
                    button.setStyleSheet(button.styleSheet() + f"""
                        QPushButton {{ 
                            background-color: {ORANGE_COLOR}; 
                            color: {WHITE};
                            font-weight: bold;
                        }}
                        QPushButton:hover {{ background-color: #e67e22; }}
                    """)

                # Funções de limpeza -> Cinza
                elif button_text in 'C◀':
                    button.setStyleSheet(button.styleSheet() + f"""
                        QPushButton {{ background-color: {SPECIAL_OP_COLOR}; }}
                    """)

                # Botão de Igual -> Azul
                elif button_text == '=':
                    button.setStyleSheet(button.styleSheet() + f"""
                        QPushButton {{ 
                            background-color: {PRIMARY_COLOR}; 
                            color: {WHITE};
                            font-weight: bold;
                        }}
                        QPushButton:hover {{ background-color: #16658a; }}
                    """)

                self.addWidget(button, i, j)
                self._configButton(button)

    def _configButton(self, button):
        text = button.text()

        if text == 'C':
            button.clicked.connect(self.display.clear)

        elif text == '◀':
            button.clicked.connect(self.display.backspace)

        elif text == '=':
            button.clicked.connect(self._eq)

        else:
            # Envia o texto do botão para o display
            button.clicked.connect(
                lambda *args, t=text: self.display.insert(t)
            )

    def _eq(self):
        equation = self.display.text()

        # substituindo o símbolo de potência ^ pelo padrão do Python **
        equation = equation.replace('^', '**')

        try:
            # Realizando o cálculo
            result = eval(equation)
            self.display.clear()
            self.display.insert(str(result))

        except Exception:
            self.display.clear()
            self.display.insert('Erro')

        # Devolve o foco para o display após o cálculo
        self.display.setFocus()
