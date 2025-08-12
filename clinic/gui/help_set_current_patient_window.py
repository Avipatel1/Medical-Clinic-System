from PyQt6.QtWidgets import QDialog, QVBoxLayout, QPlainTextEdit, QPushButton

class HelpSetCurrentPatientWindow(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Help - Set Current Patient")
        self.resize(580, 300)  # Adjusted size for better usability

        # Instructions for setting the current patient
        help_text = """
        To set a patient as the current patient, follow these steps:

        1. Enter the PHN (Personal Health Number) of the patient you want to set as the current patient.
        2. Click the "Set Current Patient" button to proceed.
        3. If the patient exists in the system:
           - They will be set as the current patient.
           - A confirmation message will appear.
           - You will be able to Create and manage notes for this patient.
        4. If the patient does not exist:
           - An error message will be displayed indicating the patient was not found.

        **Tips**:
        - Ensure the PHN is entered correctly to avoid errors.
        - Once a current patient is set, you can perform operations like creating or managing notes.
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
