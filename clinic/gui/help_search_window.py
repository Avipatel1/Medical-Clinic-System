from PyQt6.QtWidgets import QDialog, QVBoxLayout, QPlainTextEdit, QPushButton

class HelpSearchPatientWindow(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Help - Search Patient")
        self.resize(500, 280)  # Adjusted size for better usability

        # Instructions for searching a patient
        help_text = """
        To search for a patient in the system, follow these steps:

        1. Enter the PHN (Personal Health Number) of the patient you want to search for.
        2. Click the "Search" button to initiate the search.
        3. If the patient is found, their details will be displayed on the screen.
        4. If the patient is not found, a message will appear stating "Patient not found".

        **Tips**:
        - Double-check the PHN to ensure it is entered correctly.
        - Use the "Back" button to return to the main menu if needed.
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
