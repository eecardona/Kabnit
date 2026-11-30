from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QWidget, QLabel, QVBoxLayout, QHBoxLayout, QPushButton, QButtonGroup, QSizePolicy

class QuestionPageOne(QWidget):
    def __init__(self):
        super().__init__()

        # CREATION OF MODULES SEPERATED WITH ANY PROPERTIES SET
        self.question = QLabel("Where is your PostgreSQL server hosted?")
        self.question.setProperty("role", "h1")
        self.question.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.button_group = QButtonGroup(self)
        self.button_group.setExclusive(True)

        # LAYOUT DESIGN AND WIDGET INSERTIONS
        layout = QVBoxLayout()
        layout.addStretch()
        layout.addStretch()
        layout.addWidget(self.question)
        layout.addStretch()

        answers_layout = QHBoxLayout()
        answers_layout.setContentsMargins(32, 16, 32 , 16)
        answers_layout.setSpacing(32)

        answers_layout.addStretch()

        for label in ("localhost", "external host"):
            button = QPushButton(label)
            button.setCheckable(True)
            button.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
            button.setMinimumHeight(44)
            self.button_group.addButton(button)
            answers_layout.addWidget(button)
        answers_layout.addStretch()

        layout.addLayout(answers_layout)
        layout.addStretch()
        layout.addStretch()

        self.button_group.buttons()[0].setChecked(True)

        self.setLayout(layout)
