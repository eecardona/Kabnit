from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QWidget, QLabel,QLineEdit, QVBoxLayout

class WelcomeScreen(QWidget):
    def __init__(self):
        super().__init__()

        # CREATION OF MODULES SEPERATED WITH ANY PROPERTIES SET
        self.splash = QLabel("Welcome to Kabnit!")
        self.splash.setProperty("role", "h1")

        self.subtitle = QLabel("Please enter a username to identify you:")
        self.subtitle.setProperty("role", "h3")

        self.input = QLineEdit()
        self.input.setPlaceholderText("Username")
        self.input.setMaximumWidth(300)
        self.input.setAlignment(Qt.AlignmentFlag.AlignCenter)



        # LAYOUT DESIGN AND WIDGET INSERTIONS
        layout = QVBoxLayout()

        layout.addStretch()
        layout.addStretch()
        layout.addWidget(self.splash, alignment=Qt.AlignmentFlag.AlignHCenter)
        layout.addStretch()
        layout.addWidget(self.subtitle, alignment=Qt.AlignmentFlag.AlignHCenter)
        layout.addStretch()
        layout.addStretch()
        layout.addWidget(self.input, alignment=Qt.AlignmentFlag.AlignHCenter)
        layout.addStretch()
        layout.addStretch()
        layout.addStretch()

        self.setLayout(layout)
