import sys
from pathlib import Path

# Configuração de caminhos para funcionar no PC e no .exe
if getattr(sys, 'frozen', False):
    ROOT_DIR = Path(sys._MEIPASS)  # type: ignore
else:
    ROOT_DIR = Path(__file__).parent

WINDOW_ICON_PATH = ROOT_DIR / 'icon.jpg'

# Cores QSS (CSS)
PRIMARY_COLOR = '#1e81b0'    # Azul (Igual)
ORANGE_COLOR = '#f39c12'     # Laranja (Sinais)
SPECIAL_OP_COLOR = '#f0f0f0'  # Cinza (C e Apagar)
WHITE = '#ffffff'
TEXT_COLOR = '#000000'
