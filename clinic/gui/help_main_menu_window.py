from PyQt6.QtWidgets import QMainWindow, QVBoxLayout, QPlainTextEdit, QPushButton, QWidget


class HelpMainMenuWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Help - Main Menu")
        self.resize(700, 450)  # Adjusted window size for better readability

        # Instructions for using the main menu screen
        instructions = """
        Welcome to the Main Menu! Here's how you can navigate the application:

        1. **Create Patient**:
           - Add a new patient to the system by providing their details such as 
             PHN (Personal Health Number), Name, Birth Date, Phone, Email, and Address.

        2. **Search Patient**:
           - Search for an existing patient by entering their PHN or other identifying details.

        3. **Update Patient**:
           - Update the information of an existing patient, such as their contact information or address.

        4. **Delete Patient**:
           - Remove a patient permanently from the system.

        5. **Set Current Patient**:
           - Choose a specific patient as the "current patient" to perform actions like creating or managing notes.

        6. **Create Note**:
           - Add a note for the currently selected patient. Notes can include medical history, updates, or observations.

        7. **Retrieve Notes**:
           - View all the notes associated with the currently selected patient.

        8. **Update Note**:
           - Edit or update an existing note for the current patient.

        9. **Logout**:
           - Log out of the system and return to the login screen.

        **Navigation Tips**:
        - Use the "Back" button in any screen to return to the Main Menu.
        - If you encounter any issues, consult the help buttons available on specific screens for detailed instructions.

        Enjoy using the application!
        """

        # Layout and Widgets
        layout = QVBoxLayout()

        # QPlainTextEdit for instructions
        self.text_edit = QPlainTextEdit()
        self.text_edit.setReadOnly(True)  # Ensure the text cannot be edited
        self.text_edit.setPlainText(instructions)
        layout.addWidget(self.text_edit)

        # Close button to exit the help window
        close_button = QPushButton("Close")
        close_button.clicked.connect(self.close)
        layout.addWidget(close_button)

        # Set the central widget
        widget = QWidget()
        widget.setLayout(layout)
        self.setCentralWidget(widget)
