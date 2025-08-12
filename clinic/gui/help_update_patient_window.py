from PyQt6.QtWidgets import QDialog, QVBoxLayout, QPlainTextEdit, QPushButton

class HelpUpdatePatientWindow(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Help - Update Patient")
        self.resize(540, 380)  # Adjusted size for better readability

        # Instructions for updating a patient's details
        help_text = """
        To update a patient's details, follow these steps:

        1. Enter the PHN (Personal Health Number) of the patient you want to update.
        2. Once the PHN is entered, you can modify the following fields:
           - Name
           - New PHN (can also remain the same)
           - Birth Date
           - Phone Number
           - Email Address
           - Home Address
        3. Click the 'Update' button to save the changes.
        4. If the patient is not found, an error message will appear, indicating that the update could not be completed.

        **Tips**:
        - Ensure that the PHN is entered correctly to locate the correct patient.
        - Double-check all updated fields before clicking the 'Update' button to avoid mistakes.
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
