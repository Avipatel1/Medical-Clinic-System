from PyQt6.QtWidgets import QDialog, QVBoxLayout, QPlainTextEdit, QPushButton

class HelpDeletePatientWindow(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Help - Delete Patient")
        self.resize(500, 300)  # Adjusted size for better usability

        # Instructions for deleting a patient
        help_text = """
        To delete a patient from the system, follow these steps:

        1. Enter the PHN (Personal Health Number) of the patient you want to delete.
        2. Click the "Delete" button to remove the patient from the system.
        3. If the patient exists, they will be deleted, and a confirmation message will appear.
        4. If the patient does not exist, an error message will be displayed.

        **Important Notes**:
        - Deleting a patient is irreversible, so proceed with caution.
        - Ensure the PHN is entered correctly to avoid errors or deleting the wrong patient.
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
