from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import QDialog, QLabel, QLineEdit, QDialogButtonBox, QVBoxLayout,QHBoxLayout, QFormLayout, QPushButton
from bloolib import postgres_check, save_credentials, validate_credentials

class LoginDialog(QDialog):
    login_successful = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.test_passed = False

        self.setWindowTitle("Postgres Log in")
        self.message = QLabel("Postgres Server Login")
        self.message.setProperty("role", "h1")
        self.subtitle = QLabel("Please enter the details for your postgres server")
        self.subtitle.setProperty("role", "h3")

        # Widget Creation
        self.host_input = QLineEdit()
        self.db_input = QLineEdit()
        self.username_input = QLineEdit()
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.port_input = QLineEdit()
        self.port_input.setPlaceholderText("Default:5432")

        label_width = 128


        def make_label(text):
            label = QLabel(text)
            label.setFixedWidth(label_width)
            label.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
            return label

        host_label = make_label("Host:")
        host_label.setToolTip("This will be your server ip")

        # Form Organization
        form = QFormLayout()
        form.addRow(host_label, self.host_input)
        form.addRow(make_label("Database Name:"), self.db_input)
        form.addRow(make_label("Username:"), self.username_input)
        form.addRow(make_label("Password:"), self.password_input)
        form.addRow(make_label("Port:"), self.port_input)

        buttons = QDialogButtonBox()

        self.login_button = buttons.addButton(
            "Log in",
            QDialogButtonBox.ButtonRole.AcceptRole,
        )
        self.login_button.setEnabled(False)

        buttons.addButton(QDialogButtonBox.StandardButton.Cancel)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)

        test = QPushButton("Test Connection")
        test.clicked.connect(self.test_connection)

        # Layout Organization
        button_row = QHBoxLayout()
        button_row.addWidget(test)
        button_row.addStretch()
        button_row.addWidget(buttons)

        self.status_label = QLabel("")
        self.status_label.setWordWrap(True)


        for field in (
            self.host_input,
            self.db_input,
            self.username_input,
            self.password_input,
            self.port_input,
        ):
            field.textChanged.connect(self.credentials_changed)

        layout = QHBoxLayout(self)
        layout.addStretch()

        page_layout = QVBoxLayout()
        page_layout.addStretch()
        page_layout.addStretch()
        page_layout.addWidget(self.message)
        page_layout.addStretch()
        page_layout.addWidget(self.subtitle)
        page_layout.addStretch()
        page_layout.addStretch()
        page_layout.addLayout(form)
        page_layout.addLayout(button_row)
        page_layout.addWidget(self.status_label)
        page_layout.addStretch()
        page_layout.addStretch()
        page_layout.addStretch()

        layout.addLayout(page_layout)
        layout.addStretch()

    def test_connection(self):
        host, db, username, password, port = self.credentials()

        if validate_credentials(host, db, username, password, port):
            self.test_passed = True
            self.login_button.setEnabled(True)
            self.status_label.setText("**Success!** Connection test passed.")
            self.status_label.setStyleSheet("color: green;")
        else:
            self.test_passed = False
            self.login_button.setEnabled(False)
            self.status_label.setText("**Fail!** Check your details.")
            self.status_label.setStyleSheet("color: red;")

    def credentials_changed(self, _text):
        self.test_passed = False
        self.login_button.setEnabled(False)
        self.status_label.setText("**Warning!** Credentials changed. Test connection again.")
        self.status_label.setStyleSheet("color: yellow;")


    def credentials(self):
        return self.host_input.text(), self.db_input.text(), self.username_input.text(), self.password_input.text(), self.port_input.text()

    def accept(self):
        if not self.test_passed:
            self.status_label.setText("Test the connection before logging in.")
            return

        save_credentials(self)
        self.on_login_success()
        super().accept()

    def on_login_success(self):
        self.login_successful.emit()
