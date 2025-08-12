from PyQt6.QtWidgets import QDialog, QVBoxLayout, QPlainTextEdit, QPushButton

class HelpCreateNoteWindow(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Help - Create Note")
        self.resize(540, 350)  # Adjusted size for better usability

        # Instructions for creating a note
        help_text = """
        To create a new note for a patient, follow these steps:

        1. If you haven't set a current patient, first go back and set a current patient.
        2. Once the current patient is set, write the note you want in the text box.
        3. Click the "Create Note" button to save the note for the current patient.
        4. The note will be stored and associated with the patient in the system.
        5. A note code (1,2,3...) will be assigned to the note along with the current date/time.
        6. If successful, a confirmation message will be displayed.
        7. If there is an issue (e.g., the patient is not selected), an error message will appear.

        **Tips**:
        - Ensure the selected patient is correct before creating a note.
        - Provide clear and concise content for the note to avoid ambiguity.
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
