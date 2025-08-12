import sys
from PyQt6.QtCore import QAbstractTableModel, Qt
from PyQt6.QtGui import QStandardItemModel, QStandardItem, QPixmap
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QVBoxLayout, QWidget, QMessageBox, QLineEdit, QLabel, QInputDialog,
    QFormLayout, QDialogButtonBox, QDialog, QTableView, QAbstractItemView, QPlainTextEdit
)

from clinic.controller import Controller
from clinic.exception.invalid_login_exception import InvalidLoginException
from clinic.exception.duplicate_login_exception import DuplicateLoginException
from clinic.exception.invalid_logout_exception import InvalidLogoutException
from clinic.exception.illegal_access_exception import IllegalAccessException
from clinic.exception.illegal_operation_exception import IllegalOperationException
from clinic.exception.no_current_patient_exception import NoCurrentPatientException

from clinic.gui.patienttablemodel import PatientTableModel
from clinic.gui.help_main_menu_window import HelpMainMenuWindow
from clinic.gui.help_login_window import HelpLoginWindow
from clinic.gui.help_create_patient_window import HelpCreatePatientWindow
from clinic.gui.help_search_window import HelpSearchPatientWindow
from clinic.gui.help_retrieve_patients_window import HelpRetrievePatientWindow
from clinic.gui.help_update_patient_window import HelpUpdatePatientWindow
from clinic.gui.help_delete_patient_window import HelpDeletePatientWindow
from clinic.gui.help_set_current_patient_window import HelpSetCurrentPatientWindow
from clinic.gui.help_create_note_window import HelpCreateNoteWindow
from clinic.gui.help_retrieve_notes_window import HelpRetrieveNotesWindow
from clinic.gui.help_update_note_window import HelpUpdateNoteWindow


class ClinicGUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Medical Clinic System")
        self.setGeometry(500, 350, 400, 500)
        self.controller = None  # Initialize the controller later after login
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.layout = QVBoxLayout()
        self.central_widget.setLayout(self.layout)
        # Start with the login screen
        self.show_login_screen()
        
    def create_button(self, label, method):
        # Easy function that creates a button, labels it, connects it, and adds to the widget
        # We'll need to create many buttons, so a function that takes care of this is really useful
        button = QPushButton(label)
        button.clicked.connect(method)
        self.layout.addWidget(button)

    def show_login_screen(self):
        # Clear any existing layout, set proper placement and sizing for the login screen
        self.setWindowTitle("Medical Clinic System: Login")
        self.setMinimumHeight(150)
        self.setMinimumWidth(400)
        self.clear_layout(self.layout)
        self.setGeometry(500, 350, 410, 200)
        # Login form
        # Create a place where the user can enter a username
        
        self.username_label = QLabel("Username:")
        self.layout.addWidget(self.username_label)
        self.username_input = QLineEdit()
        self.layout.addWidget(self.username_input)
        # Create a place where the user can enter a password, make sure it's hidden
        self.password_label = QLabel("Password:")
        self.layout.addWidget(self.password_label)
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.layout.addWidget(self.password_input)
        # A button to login
        self.create_button("Login", self.login)
        self.create_button("Help", self.help_login)
        self.create_button("Quit", self.login_quit)

    def login_quit(self):
        QApplication.quit()

    def help_login(self):
        self.help_login_window = HelpLoginWindow()
        self.help_login_window.show()
        
    def show_main_menu(self):
        # Clear the layout to display the main menu
        self.setWindowTitle("Medical Clinic System")
        self.clear_layout(self.layout)
        self.setMinimumWidth(300)
        self.setMinimumHeight(400)
        self.setGeometry(500, 250, 400, 500)
        # Main menu buttons
        self.create_button("Add New Patient", self.show_create_patient_menu)
        self.create_button("Search Patient by PHN", self.show_search_menu)
        self.create_button("Retrieve Patients by Name", self.show_retrieve_patients)
        self.create_button("Update Patient", self.show_update_patient_menu)
        self.create_button("Remove Patient", self.show_delete_patient_menu)
        self.create_button("List All Patients", self.list_all_patients)
        # Current patient management buttons
        self.create_button("Set Current Patient", self.show_set_current_patient)
        self.create_button("Unset Current Patient", self.unset_current_patient)
        self.create_button("Get Current Patient", self.get_current_patient)
        # For Handling notes
        self.create_button("Create Note", self.show_create_note)
        self.create_button("Retrieve Notes", self.show_retrieve_notes)
        self.create_button("Update Note", self.show_update_note)
        self.create_button("List Full Patient Record", self.show_list_full_patient_record)
        self.create_button("Help", self.help_main_menu)
        self.create_button("Log Out", self.logout)

    def help_main_menu(self):
        self.help_main_menu_window = HelpMainMenuWindow()
        self.help_main_menu_window.show()

    def login(self):
        username = self.username_input.text()
        password = self.password_input.text()
        
        try:
            self.controller = Controller(autosave=True)
            self.controller.login(username, password)
            self.show_main_menu()  # Switch to the main menu
        except InvalidLoginException:
            QMessageBox.critical(self, "Login Failed", "Invalid username or password. Please try again.")
            self.show_login_screen()
        except DuplicateLoginException:
            QMessageBox.critical(self, "Login Failed", "This user is already logged in.")
            self.show_login_screen()

    def logout(self):
        reply = QMessageBox.question(
            self, "Log Out", "Are you sure you want to log out?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            QMessageBox.information(self, "Log Out", "Logged out successfully.")
            self.controller.logout()  # Logout from the controller
            self.show_login_screen()  # Return to the login screen
        if reply == QMessageBox.StandardButton.No:
            self.show_main_menu()

    def show_search_menu(self):
        # Clear the layout to display the search menu
        self.setWindowTitle("Search For A Patient")
        self.setMinimumWidth(300)
        self.setMinimumHeight(100)
        self.clear_layout(self.layout)
        self.setGeometry(500, 350, 150, 150)
        # Add label and input field for user to enter PHN
        phn_label = QLabel("Enter the Personal Health Number (PHN):")
        self.layout.addWidget(phn_label)
        self.phn_input = QLineEdit()  # Save input field as an instance variable
        self.layout.addWidget(self.phn_input)
        # Add search and Back button
        self.create_button("Search", self.search_patient)
        self.create_button("Help", self.help_search)
        self.create_button("Back", self.show_main_menu)
    
    def help_search(self):
        self.help_search_window = HelpSearchPatientWindow()
        self.help_search_window.show()
    
    def search_patient(self):
        try:
            # Get the PHN from the input field, need to convert to int because phn is an integer
            phn = int(self.phn_input.text())
            # Search for the patient using the controller
            patient = self.controller.search_patient(phn)
            if patient:
                # Display the patient details if found
                self.display_patient(patient)
            else:
                # If it fails to find a patient, just reactivate show_search_menu() so user can try again immediately
                QMessageBox.information(self, "Search Failed", "No patient is registered with this PHN.")
                self.show_search_menu()
        except ValueError:
            QMessageBox.critical(self, "Invalid Input", "PHN must be a valid integer.")
            self.show_search_menu()
    
    def show_create_patient_menu(self):
        # Clear the layout to display the create patient menu with appropriate size settings and placement
        self.setWindowTitle("Create A New Patient")
        self.setMinimumWidth(250)
        self.setMinimumHeight(400)
        self.clear_layout(self.layout)
        self.setGeometry(500, 350, 300, 400)
        # Create input fields and labels for patient details
        fields = [
            "Personal Health Number (PHN):",
            "Full Name:",
            "Birth Date (YYYY-MM-DD):",
            "Phone Number:",
            "Email:",
            "Address:"
        ]
        self.patient_inputs = {}  # Dictionary to store input fields
        # We iterate over the values in fields and create a place where the user can input the corresponding information to create a patient
        for f in fields:
            label = QLabel(f)
            self.layout.addWidget(label)
            input_field = QLineEdit()
            self.layout.addWidget(input_field)
            self.patient_inputs[f] = input_field
        # Create two buttons to either Create the new patient or go Back to main menu
        self.create_button("Create", self.create_patient)
        self.create_button("Help", self.help_create_patient)
        self.create_button("Back", self.show_main_menu)
    
    def help_create_patient(self):
        self.help_create_patient_window = HelpCreatePatientWindow()
        self.help_create_patient_window.show()

    def create_patient(self):
        try:
            # Extract input values from the input fields
            phn = int(self.patient_inputs["Personal Health Number (PHN):"].text())
            name = self.patient_inputs["Full Name:"].text()
            birth_date = self.patient_inputs["Birth Date (YYYY-MM-DD):"].text()
            phone = self.patient_inputs["Phone Number:"].text()
            email = self.patient_inputs["Email:"].text()
            address = self.patient_inputs["Address:"].text()
            # Validate and create the patient using the controller and go back to main menu
            self.controller.create_patient(phn, name, birth_date, phone, email, address)
            QMessageBox.information(self, "Success", "Patient added to the system.")
            self.show_main_menu()
        # If it gets an error, then catch the error and reactivate show_create_patient_menu() to let user try again, with cleared fields
        except ValueError:
            QMessageBox.critical(self, "Invalid Input", "PHN must be a valid integer.")
            self.show_create_patient_menu()
        except IllegalOperationException:
            QMessageBox.critical(self, "Error", f"There is already a patient registered with PHN {phn}.")
            self.show_create_patient_menu()

    def display_patient(self, patient):
        # This function takes a patient and displays their information in a QMessageBox
        if not patient:
            QMessageBox.warning(self, "No Data", "No patient data available to display.")
            return
        # Create the patient information string
        info = (
            f"Personal Health Number (PHN): {patient.phn if patient.phn else 'N/A'}\n"
            f"Full Name: {patient.name if patient.name else 'N/A'}\n"
            f"Birth Date: {patient.birth_date if patient.birth_date else 'N/A'}\n"
            f"Phone Number: {patient.phone if patient.phone else 'N/A'}\n"
            f"Email: {patient.email if patient.email else 'N/A'}\n"
            f"Address: {patient.address if patient.address else 'N/A'}\n"
        )
        # Show the information in a message box
        QMessageBox.information(self, "Patient Information", info)


    def clear_layout(self, layout):
        # Check if there are any items in the layout
        while layout.count() > 0:
            # Get the first item in the layout
            layout_item = layout.takeAt(0)
            # If the item is a widget (not a spacer or other layout item)
            widget = layout_item.widget()
            if widget:
                # Schedule the widget for deletion
                widget.deleteLater()

    def show_retrieve_patients(self):
        # Clear the layout to prepare for the display and placement of the window
        self.setWindowTitle("Retrieve Patients")
        self.setMinimumWidth(150)
        self.setMinimumHeight(150)
        self.clear_layout(self.layout)
        self.setGeometry(500, 250, 250, 150)
        # Create a label and input field for searching by name
        self.search_label = QLabel("Enter patient name to search:")
        self.layout.addWidget(self.search_label)
        self.name_input = QLineEdit()
        self.layout.addWidget(self.name_input)
        # Create buttons for Retrieve a patient or going Back to the main menu
        self.create_button("Retrieve", self.retrieve_patients)
        self.create_button("Help", self.help_retrieve_patients)
        self.create_button("Back", self.show_main_menu)
            
    def help_retrieve_patients(self):
        self.help_retrieve_patients_window = HelpRetrievePatientWindow()
        self.help_retrieve_patients_window.show()

    def retrieve_patients(self):
        try:
            # Get the user input and use controller's retrieve_patients function to find the patient
            search_string = self.name_input.text()
            if not search_string:
                QMessageBox.warning(self, "Invalid Input", "Search string cannot be empty.")
                return
            found_patients = self.controller.retrieve_patients(search_string)
            if found_patients:
                # Use PatientTableModel to display results in a QTableView
                model = PatientTableModel(found_patients)
                self.table_view = QTableView()
                self.table_view.setModel(model)
                self.clear_layout(self.layout)  # Clear layout before adding table view
                self.setGeometry(500, 250, 650, 450) # Alter setGeometry to include entire table
                self.layout.addWidget(self.table_view)
                self.table_view.resizeColumnsToContents()
                # Want to be able to go back to retrieve more patients if the user desires
                self.create_button("Back", self.show_retrieve_patients)
            else:
                QMessageBox.information(self, "No Results", f"No patients found with name: {search_string}")
                self.show_retrieve_patients()
        except IllegalAccessException:
            QMessageBox.critical(self, "Access Denied", "You must log in first.")
          
    def show_update_patient_menu(self):
        # clear the layout and make appropriate size and placement for update patient window
        self.setWindowTitle("Update A Patient")
        self.setMinimumWidth(70)
        self.setMinimumHeight(100)
        self.clear_layout(self.layout)
        self.setGeometry(500, 250, 300, 450)
        # Create input fields and labels for updating patient details
        fields = [
            "Current PHN (Patient to Update):",
            "New PHN:",
            "Full Name:",
            "Birth Date (YYYY-MM-DD):",
            "Phone Number:",
            "Email:",
            "Address:"
        ]
        self.update_inputs = {}  # Dictionary to store input fields
        # Iterate through the values in fields and make a lineEdit for the user to input data for patient information
        for f in fields:
            label = QLabel(f)
            self.layout.addWidget(label)
            input_field = QLineEdit()
            self.layout.addWidget(input_field)
            self.update_inputs[f] = input_field

        # Add Update and Back buttons
        self.create_button("Update", self.update_patient)
        self.create_button("Help", self.help_update_patient)
        self.create_button("Back", self.show_main_menu)

    def help_update_patient(self):
        self.help_update_patient_window = HelpUpdatePatientWindow()
        self.help_update_patient_window.show()

    def update_patient(self):
        try:
            # Retrieve inputs from the form and assign them to the attributes required by update_patient
            current_phn = int(self.update_inputs["Current PHN (Patient to Update):"].text())
            new_phn = int(self.update_inputs["New PHN:"].text())
            name = self.update_inputs["Full Name:"].text()
            birth_date = self.update_inputs["Birth Date (YYYY-MM-DD):"].text()
            phone = self.update_inputs["Phone Number:"].text()
            email = self.update_inputs["Email:"].text()
            address = self.update_inputs["Address:"].text()
            # Update the patient and check if it was successful, if so, go back to main menu, if not, present a warning
            success = self.controller.update_patient(
                current_phn, new_phn, name, birth_date, phone, email, address
            )
            if success:
                QMessageBox.information(self, "Success", "Patient information updated successfully.")
                self.show_main_menu()
            else:
                QMessageBox.warning(self, "Update Failed", "Failed to update patient information.")
        except ValueError:
            QMessageBox.warning(self, "Invalid Input", "PHN must be a valid integer")
        except IllegalAccessException:
            QMessageBox.critical(self, "Access Denied", "You must log in first to update a patient.")
        except IllegalOperationException:
            QMessageBox.critical(self, "Operation Failed", "phn might be the same as an existing patient")
            self.show_update_patient_menu()

    def show_delete_patient_menu(self):
        # clear the layout and make appropriate size and placement for delete patient window
        self.setWindowTitle("Delete A Patient")
        self.setMinimumWidth(300)
        self.setMinimumHeight(200)
        self.clear_layout(self.layout)
        self.setGeometry(500, 250, 100, 150)
        # Add label and input field for PHN
        label = QLabel("Enter the PHN of the patient to delete:")
        self.layout.addWidget(label)
        self.phn_input = QLineEdit()
        self.layout.addWidget(self.phn_input)
        # Add Delete and Back buttons
        self.create_button("Delete", self.delete_patient)
        self.create_button("Help", self.help_delete_patient)
        self.create_button("Back", self.show_main_menu)
    
    def help_delete_patient(self):
        self.help_delete_patient_window = HelpDeletePatientWindow()
        self.help_delete_patient_window.show()

    def delete_patient(self):
        try:
            # Retrieve the PHN from the input field
            phn = int(self.phn_input.text())
            success = self.controller.delete_patient(phn)
            if success:
                QMessageBox.information(self, "Success", f"Patient with PHN {phn} was successfully deleted.")
                self.show_main_menu()
            else:
                QMessageBox.warning(self, "Delete Failed", f"Failed to delete patient with PHN {phn}.") 
        except ValueError:
            QMessageBox.warning(self, "Invalid Input", "PHN must be a valid integer")
            self.show_delete_patient_menu()    
        except IllegalAccessException:
            QMessageBox.critical(self, "Access Denied", "You must log in first to delete a patient.")
        except IllegalOperationException:
            QMessageBox.critical(self, "Operation Failed", f"No patient found with PHN {phn}, or the operation is invalid.")
            self.show_delete_patient_menu()

    def list_all_patients(self):
        # Clear layout and prepare the window size and placement to list all patients
        self.setWindowTitle("All Patients")
        self.setMinimumWidth(250)
        self.setMinimumHeight(150)
        self.clear_layout(self.layout)
        self.setGeometry(500, 250, 650, 450)
        # Fetch all patients from the controller
        patients = self.controller.list_patients()
        # Check if there are any patients, if not just go back to the main menu
        if not patients:
            QMessageBox.information(self, "No Patients", "There are no patients in the system.")
            self.show_main_menu()
            return
        # Create the QTableView
        self.table_view = QTableView(self)
        self.layout.addWidget(self.table_view)
        # Create and set the model using the PatientTableModel we created
        self.patient_model = PatientTableModel(patients)
        self.table_view.setModel(self.patient_model)
        self.table_view.resizeColumnsToContents()
        
        # Add a Back button to return to the main menu
        self.create_button("Back", self.show_main_menu)

    def show_set_current_patient(self):
        # Set the appropriate window size and placement for setting a current patient
        self.setWindowTitle("Set Current Patient")
        self.setMinimumWidth(150)
        self.setMinimumHeight(150)
        self.clear_layout(self.layout)
        self.setGeometry(500, 250, 300, 150)
        # Label and input field to get user input on phn of the patient
        self.set_patient_label = QLabel("Enter the PHN of the patient to set as current:")
        self.layout.addWidget(self.set_patient_label)
        self.set_patient_input = QLineEdit()
        self.layout.addWidget(self.set_patient_input)
        # Buttons to Set Patient and going Back to the main menu
        self.create_button("Set Patient", self.set_current_patient)
        self.create_button("Help", self.help_set_patient)
        self.create_button("Back", self.show_main_menu)

    def help_set_patient(self):
        self.help_set_current_patient_window = HelpSetCurrentPatientWindow()
        self.help_set_current_patient_window.show()

    def set_current_patient(self):
        # Try using the set_current_patient function to set a current patient
        try:
            phn = int(self.set_patient_input.text())
            self.controller.set_current_patient(phn)
            QMessageBox.information(self, "Success", f"Patient with PHN {phn} is now the current patient.")
            self.show_main_menu()
        # If you get an error, show a warning, clear the fields and let the user try again
        except ValueError:
            QMessageBox.warning(self, "Invalid Input", "PHN must be a valid integer.")
            self.show_set_current_patient()
        except IllegalOperationException:
            QMessageBox.critical(self, "Error", "No patient found with the given PHN.")
            self.show_set_current_patient()
    
    def unset_current_patient(self):
        # Call function to unset the current patient if there was one set
        self.controller.unset_current_patient()
        QMessageBox.information(self, "Success", "If there was a current patient, it has been unset.")
        
    def get_current_patient(self):
        # Use the display_patient function to show the information regarding the current patient
        current_patient = self.controller.get_current_patient()
        if current_patient:
            self.display_patient(current_patient)
        else:
            QMessageBox.information(self, "No Current Patient", "There is no current patient set.")

    def show_create_note(self):
        # Setup the window placement and size for create note window
        self.setWindowTitle("Create A Note")
        self.setMinimumWidth(150)
        self.setMinimumHeight(150)
        self.clear_layout(self.layout)
        self.setGeometry(500, 250, 600, 150)
        # Label and input field for the note text
        self.create_note_label = QLabel("Enter note text:")
        self.layout.addWidget(self.create_note_label)
        self.note_text_input = QLineEdit()
        self.layout.addWidget(self.note_text_input)
        # Buttons for Create Note and going Back to main menu
        self.create_button("Create Note", self.create_note)
        self.create_button("Help", self.help_create_note)
        self.create_button("Back", self.show_main_menu)

    def help_create_note(self):
        self.help_create_note_window = HelpCreateNoteWindow()
        self.help_create_note_window.show()

    def create_note(self):
        # Use the user input note text to create a note using create_note function
        try:
            note_text = self.note_text_input.text().strip()
            if not note_text:
                QMessageBox.warning(self, "Invalid Input", "Note text cannot be empty.")
                return
            new_note = self.controller.create_note(note_text)
            # If successful, go back to main menu
            QMessageBox.information(self, "Success", f"Note created with code {new_note.code}.")
            self.show_main_menu()
        except NoCurrentPatientException:
            QMessageBox.critical(self, "Error", "No current patient is selected. Please set a current patient first.")
            self.show_set_current_patient()
        except IllegalAccessException:
            QMessageBox.critical(self, "Access Denied", "You must log in to create a note.")

    def show_retrieve_notes(self):
        # Set window placement and size for retrieve notes
        self.setWindowTitle("Retrieve Notes For Current Patient")
        self.setMinimumWidth(150)
        self.setMinimumHeight(150)
        self.clear_layout(self.layout)
        self.setGeometry(500, 250, 450, 200)
        # Label and input field for the search string
        self.retrieve_label = QLabel("Enter keyword to search for notes:")
        self.layout.addWidget(self.retrieve_label)
        self.search_input = QLineEdit()
        self.layout.addWidget(self.search_input)
        # QPlainTextEdit to display retrieved notes, we want this to be read-only
        self.notes_display = QPlainTextEdit()
        self.notes_display.setReadOnly(True)
        self.layout.addWidget(self.notes_display)
        # Buttons for Search Notes and going Back to main menu
        self.create_button("Search Notes", self.retrieve_notes)
        self.create_button("Help", self.help_retrieve_notes)
        self.create_button("Back", self.show_main_menu)

    def help_retrieve_notes(self):
        self.help_retrieve_notes_window = HelpRetrieveNotesWindow()
        self.help_retrieve_notes_window.show()

    def retrieve_notes(self):
        try:
            # Given a search string from the user, call the retrieve_notes function
            search_string = self.search_input.text().strip()
            if not search_string:
                QMessageBox.warning(self, "Invalid Input", "Search string cannot be empty.")
                return
            # Retrieve matching notes using the controller
            matching_notes = self.controller.retrieve_notes(search_string)
            if matching_notes:
                # Display notes in QPlainTextEdit
                self.setGeometry(500, 250, 450, 650)
                notes_text = "\n\n".join(f"Code: {note.code}\nText: {note.text}\nTimestamp: {note.timestamp}" for note in matching_notes)
                self.notes_display.setPlainText(notes_text)
            else:
                self.notes_display.setPlainText("No notes found matching the search string.")
        except NoCurrentPatientException:
            QMessageBox.critical(self, "Error", "No current patient is selected. Please set a current patient first.")

    def show_update_note(self):
        # Set appropriate size and placement for update notes
        self.setWindowTitle("Update A Note")
        self.setMinimumWidth(150)
        self.setMinimumHeight(150)
        self.clear_layout(self.layout)
        self.setGeometry(500, 250, 450, 200)
        # Input line and label for note code by the user
        self.code_label = QLabel("Enter Note Code to Update:")
        self.layout.addWidget(self.code_label)
        self.code_input = QLineEdit()
        self.layout.addWidget(self.code_input)
        # Input line and label for new note text by user
        self.text_label = QLabel("Enter New Note Text:")
        self.layout.addWidget(self.text_label)
        self.text_input = QLineEdit()
        self.layout.addWidget(self.text_input)
        # Buttons for Update Note and going Back to main menu
        self.create_button("Update Note", self.update_note)
        self.create_button("Help", self.help_update_note)
        self.create_button("Back", self.show_main_menu)
    
    def help_update_note(self):
        self.help_update_note_window = HelpUpdateNoteWindow()
        self.help_update_note_window.show()
        
    def update_note(self):
        try:
            # Get input values from user
            note_code = self.code_input.text().strip()
            new_text = self.text_input.text().strip()
            # Need both inputs in field
            if not note_code or not new_text:
                QMessageBox.warning(self, "Invalid Input", "Both Note Code and Note Text are required.")
                return
            # Attempt to update the note using the controller
            note_code = int(note_code)  # Ensure the code is an integer
            updated = self.controller.update_note(note_code, new_text)
            # Go Back to main menu once updated note
            if updated:
                QMessageBox.information(self, "Success", "Note updated successfully!")
                self.show_main_menu()
            else:
                # Clear fields and let user try again
                QMessageBox.warning(self, "Error", "Note with the given code does not exist.")
                self.show_update_note()

        except ValueError:
            QMessageBox.warning(self, "Invalid Input", "Note Code must be a valid number.")
        except NoCurrentPatientException:
            QMessageBox.critical(self, "Error", "No current patient is selected. Please set a current patient first.")

    def show_list_full_patient_record(self):
        # Uses QPlainTextEdit to display the patient record for current patient
        self.setWindowTitle("Current Patient Notes")
        self.clear_layout(self.layout)
        self.record_display = QPlainTextEdit()
        self.record_display.setReadOnly(True)  # Prevent user edits
        self.layout.addWidget(self.record_display)
        # Button for going Back to main menu
        self.create_button("Back", self.show_main_menu)
        # Call the list_full_patient_record function to display everything
        self.list_full_patient_record()

    def list_full_patient_record(self):
        try:
            # Get the list of notes from the controller
            notes = self.controller.list_notes()
            if not notes:
                self.record_display.setPlainText("No notes available for the current patient.")
                return
            # Format and display notes
            formatted_notes = ""
            for note in notes:
                formatted_notes += f"Code: {note.code}\n"
                formatted_notes += f"Text: {note.text}\n"
                formatted_notes += f"Timestamp: {note.timestamp}\n"
                formatted_notes += "-" * 40 + "\n" # Separates the notes
            self.record_display.setPlainText(formatted_notes)
        except NoCurrentPatientException:
            QMessageBox.critical(self, "Error", "No current patient is selected. Please set a current patient first.")
            self.show_main_menu()
            
def main():
    app = QApplication(sys.argv)
    window = ClinicGUI()
    window.show()
    app.exec()
    
if __name__ == '__main__':
    main()
