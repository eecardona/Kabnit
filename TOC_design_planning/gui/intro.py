from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QMainWindow, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QWidget, QStackedWidget

from .welcome import WelcomeScreen
from .q1 import QuestionPageOne
from .login_form import LoginDialog

class Bezel(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Kabnit Installation Wizard")

        # CREATION OF MODULES SEPERATED WITH ANY PROPERTIES SET
        self.title = QLabel("Kabnit Installation Wizard")
        self.title.setProperty("role", "h1")
        self.title.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop)

        self.back_button = QPushButton("Back")
        self.next_button = QPushButton("Next")

        # LAYOUT DESIGN AND WIDGET INSERTIONS
        central = QWidget()
        self.setCentralWidget(central)

        layout = QVBoxLayout(central)
        layout.addWidget(self.title)

        self.page_classes = [WelcomeScreen, QuestionPageOne, LoginDialog]
        self.pages = QStackedWidget()

        for page_class in self.page_classes:
            self.pages.addWidget(page_class())

        layout.addWidget(self.pages, stretch=1)

        controls = QHBoxLayout()

        self.page_dots = []

        for _ in range(self.pages.count()):
            dot = QLabel()
            dot.setFixedSize(12, 12)
            self.page_dots.append(dot)
            controls.addWidget(dot)

        self.pages.currentChanged.connect(self.update_page_dots)
        self.update_page_dots(self.pages.currentIndex())

        controls.addStretch()
        controls.addWidget(self.back_button)
        controls.addWidget(self.next_button)

        layout.addWidget(self.pages, stretch=1)
        layout.addLayout(controls)

        self.back_button.clicked.connect(self.show_previous_page)
        self.next_button.clicked.connect(self.show_next_page)

        self.update_navigation()

    def show_previous_page(self):
        index = self.pages.currentIndex()
        if index > 0:
            self.pages.setCurrentIndex(index - 1)
        self.update_navigation()

    def show_next_page(self):
        index = self.pages.currentIndex()
        if index < self.pages.count() - 1:
            self.pages.setCurrentIndex(index + 1)
        self.update_navigation()

    def update_navigation(self):
        index = self.pages.currentIndex()
        self.back_button.setEnabled(index > 0)
        self.next_button.setEnabled(index < self.pages.count() - 1)
        self. update_page_dots(index)

    def update_page_dots(self, current_index):
        for index, dot in enumerate(self.page_dots):
            color = "#333333" if index == current_index else "#cccccc"
            dot.setStyleSheet(
                f"background-color: {color}; border-radius: 6px;"
            )
