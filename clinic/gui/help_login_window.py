from PyQt6.QtWidgets import QDialog, QVBoxLayout, QPlainTextEdit, QPushButton


class HelpLoginWindow(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Help - Login Screen")
        self.resize(350, 200)  # Adjusted size for better usability

        # Instructions for the login screen
        instructions = """
        Instructions for Login Screen:

        1. Enter your username in the 'Username' field.
        2. Enter your password in the 'Password' field.
        3. Click 'Login' to attempt login.
        4. If the credentials are correct, you'll be logged in.
        5. Click 'Quit' to exit the application.

        """

        # Create layout and QPlainTextEdit for the instructions
        layout = QVBoxLayout()

        self.text_edit = QPlainTextEdit()
        self.text_edit.setReadOnly(True)  # Make the instructions non-editable
        self.text_edit.setPlainText(instructions)  # Set the instructions
        layout.addWidget(self.text_edit)

        # Add a Close button
        close_button = QPushButton("Close")
        close_button.clicked.connect(self.close)
        layout.addWidget(close_button)

        # Set the layout for the dialog
        self.setLayout(layout)
