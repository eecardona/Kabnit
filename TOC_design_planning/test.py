from pathlib import Path
from PyQt6.QtWidgets import QApplication
from PyQt6.QtGui import QFontDatabase#, QPalette
# from gui.welcome import WelcomeScreen
# from gui.q1 import QuestionPageOne
#from TOC_design_planning.gui.login_form import LoginDialog
from TOC_design_planning.gui.intro import Bezel
import logging
import sys

app = QApplication(sys.argv)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filename='kabnit.log'
)
logger = logging.getLogger(__name__)

def main():
    # WHEN THIS GETS MERGED INTO MAIN FONT PATH NEEDS TO BE UPDATED

    font_id = QFontDatabase.addApplicationFont(str(Path(__file__).resolve().parents[1] / "static" / "fonts" / "Smoov.ttf"))

    if font_id != -1:
        families = QFontDatabase.applicationFontFamilies(font_id)
        if families:
            family = families[0]
            app.setStyleSheet(
                f'QLabel[role="h1"] {{ font-family: "{family}"; font-size: 32px; }}'
                'QLabel[role="h3"] { font-size: 16px; }'
                'QPushButton {font-size: 16px; }'
            )

    window = Bezel()
    window.show()

    sys.exit(app.exec())

if __name__ == "__main__":
    main()
