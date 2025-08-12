from PyQt6.QtWidgets import QWidget, QVBoxLayout, QPlainTextEdit, QPushButton

class HelpCreatePatientWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Help - Create Patient")
        self.resize(480, 280)  # Adjusted size for better usability

        # Instructions for creating a patient
        help_text = """
        To create a new patient, please follow these steps:

        1. Enter the patient's PHN (Personal Health Number) in the provided field.
        2. Enter the patient's name, birth date, phone number, email, and address.
        3. Ensure all required fields are filled in correctly.
        4. Click the "Submit" button to save the patient record.
        5. If you wish to cancel, click the "Back" button to return to the main menu.

        **Tips**:
        - Ensure the PHN is unique and valid to avoid duplicate entries.
        - Double-check the entered information before submitting.
        """

        # Create layout and QPlainTextEdit for the help content
        layout = QVBoxLayout()

        self.text_edit = QPlainTextEdit()
        self.text_edit.setReadOnly(True)  # Make the instructions non-editable
        self.text_edit.setPlainText(help_text)  # Set the help text
        layout.addWidget(self.text_edit)

        # Close button
        close_button = QPushButton("Close")
        close_button.clicked.connect(self.close)
        layout.addWidget(close_button)

        # Set the layout for the widget
        self.setLayout(layout)
