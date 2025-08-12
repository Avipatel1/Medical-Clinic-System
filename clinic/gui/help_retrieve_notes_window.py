from PyQt6.QtWidgets import QDialog, QVBoxLayout, QPlainTextEdit, QPushButton

class HelpRetrieveNotesWindow(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Help - Retrieve Notes")
        self.resize(540, 350)

        # Layout for the dialog
        layout = QVBoxLayout()

        # QPlainTextEdit for instructions (read-only)
        self.instructions = QPlainTextEdit()
        self.instructions.setReadOnly(True)  # Ensure the text cannot be edited
        self.instructions.setPlainText("""
        Instructions for Retrieving Notes:
        
        1. Enter a keyword in the input field to search for notes related to the current patient.
        2. Click the "Search Notes" button to perform the search.
        3. The retrieved notes will be displayed in the area below the input field.
        4. If no notes match the keyword, an appropriate message will appear.
        
        Tips:
        - Use the "Back" button to return to the main menu.
        - You can search for keywords such as dates, symptoms, or other relevant details.
        - Upper/lower case in the keyword DOES matter.
                                       
        Additional Information:
        - Ensure a current patient is selected before using the retrieve notes feature.
        """)

        layout.addWidget(self.instructions)

        # Close button to dismiss the help window
        self.close_button = QPushButton("Close")
        self.close_button.clicked.connect(self.close)  # Close the dialog
        layout.addWidget(self.close_button)

        self.setLayout(layout)
