from PyQt6.QtWidgets import QDialog, QVBoxLayout, QPlainTextEdit, QPushButton

class HelpRetrievePatientWindow(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Help - Retrieve Patient")
        self.resize(440, 300)  # Adjusted size for better readability

        # Instructions for retrieving a patient's details
        help_text = """
        To retrieve a patient's details, follow these steps:

        1. Enter the name of the patient you want to retrieve.
        2. Once the name is entered, click the 'Retrieve' button to fetch the patient's details.
        3. If the patient exists in the system, their information will be displayed.
        4. If the patient is not found, a message will indicate that no patient was found containing the name.
        
        """

        # Create layout and QPlainTextEdit for the help content
        layout = QVBoxLayout()

        self.text_edit = QPlainTextEdit()
        self.text_edit.setReadOnly(True)  # Make the instructions non-editable
        self.text_edit.setPlainText(help_text)  # Set the help text
        layout.addWidget(self.text_edit)

        # Close button
        close_button = QPushButton("Close")
        close_button.clicked.connect(self.close)  # Close the help window
        layout.addWidget(close_button)

        # Set the layout for the dialog
        self.setLayout(layout)

