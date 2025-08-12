from PyQt6.QtWidgets import QDialog, QVBoxLayout, QPlainTextEdit, QPushButton

class HelpUpdateNoteWindow(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Help - Update Note")
        self.resize(550, 300)  # Adjusted size for better usability

        # Instructions for updating a note
        help_text = """
        To update an existing note, follow these steps:

        1. Type the code of the note you want to update (code=1,2,3..)
        2. After selecting the note you want to update, write the new note in the text box.
        5. Once you've finished writing, click the "Update" button to apply the changes.
        6. If no notes exist for the current patient:
           - A message will indicate that there are no notes available to update.

        **Tips**:
        - Ensure you select the correct note before making changes.
        - If you want to know which note code to update, go back and click 
            - "list all patient record" to find the note you want to update.
        - Double-check your edits before saving to prevent overwriting important details.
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
