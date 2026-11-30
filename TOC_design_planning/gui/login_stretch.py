from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import QDialog, QLabel, QLineEdit, QDialogButtonBox, QVBoxLayout, QHBoxLayout

class LoginDialog(QDialog):
    login_successful = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Postgres Log in")

        # CREATION OF MODULES SEPERATED WITH ANY PROPERTIES SET
        self.message = QLabel("Postgres Server Login")
        self.message.setProperty("role", "h1")
        self.subtitle = QLabel("Please enter the details for your postgres server")
        self.subtitle.setProperty("role", "h3")

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )
        buttons.button(QDialogButtonBox.StandardButton.Ok).setText("Log in")
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)

        # LAYOUT DESIGN AND WIDGET INSERTIONS
        layout = QVBoxLayout(self)

        fields = [
            ("host", "Host:", "", QLineEdit.EchoMode.Normal), # Eventually we want to make these auto populate if its localhost
            ("db", "Database Name:", "", QLineEdit.EchoMode.Normal),
            ("username", "Username:", "", QLineEdit.EchoMode.Normal),
            ("password", "Password:", "", QLineEdit.EchoMode.Password),
            ("port", "Port:", "Default:5432", QLineEdit.EchoMode.Normal)
        ]

        for key, label_text, placeholder, echo_mode in fields:
            row = QHBoxLayout()

            row.addStretch()
            row.addStretch()
            label = QLabel(label_text)
            textbox = QLineEdit()
            textbox.setPlaceholderText(placeholder)
            textbox.setEchoMode(echo_mode)

            row.addWidget(label)
            row.addWidget(textbox)
            row.addStretch()

            layout.addLayout(row)

        layout.addWidget(buttons)















    def credentials(self):
        return self.host_input.text(), self.db_input.text(), self.username_input.text(), self.password_input.text(), self.port_input.text()

    def accept(self):
        host, db, username, password, port = self.credentials()
        if bloolib.validate_credentials(host, db, username, password, port):
            bloolib.save_credentials(self)
            self.on_login_success()
            return True
        else:
            print("Invalid Credentials")
            return False

    def on_login_success(self):
        self.login_successful.emit()
