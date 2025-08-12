import os
import json
import tests
from clinic.patient import Patient
from clinic.patient_record import PatientRecord
from clinic.note import Note
from clinic.exception.invalid_login_exception import InvalidLoginException
from clinic.exception.duplicate_login_exception import DuplicateLoginException
from clinic.exception.invalid_logout_exception import InvalidLogoutException
from clinic.exception.illegal_access_exception import IllegalAccessException
from clinic.exception.illegal_operation_exception import IllegalOperationException
from clinic.exception.no_current_patient_exception import NoCurrentPatientException
from clinic.dao.patient_dao import PatientDAO
from clinic.dao.patient_encoder import PatientEncoder
from clinic.dao.patient_decoder import PatientDecoder
 #Data Access Object for handling patient data stored in JSON format.

class PatientDAOJSON(PatientDAO):

    def __init__(self, autosave):
        self.autosave = autosave
        self.patients = []
        if autosave:
            self.load_patients()
 #Load patients from a JSON file if it exists, handling empty files and decoding errors.
    def load_patients(self):
        if os.path.exists('clinic/patients.json'):
            try:
                with open('clinic/patients.json', 'r') as file:
                    # Check if the file is not empty
                    if file is not None:
                    #if os.path.getsize('clinic/patients.json') > 0:
                        self.patients = json.load(file, cls=PatientDecoder)
                    else:
                        self.patients = []  # Initialize as an empty list if the file is empty
            except json.JSONDecodeError:
                self.patients = []  # Handle by initializing as an empty list
        else:
            with open('clinic/patients.json', 'w') as file:
                json.dump(self.patients, file, cls=PatientEncoder, indent=4)

    def save_patients(self):
        # Save patients to patients.json
        with open('clinic/patients.json', 'w') as file:
            json.dump(self.patients, file, cls=PatientEncoder, indent=4)

    def create_patient(self, pat):
        # Checks if someone is logged in and whether or not a patient with the given phn already exists
        #if (self.is_logged() == True and self.search_patient(phn) is None):
        self.patients.append(pat)
        if self.autosave:
            self.save_patients()
        return pat

    def search_patient(self, phn):
        # Iterates through the patients list and checks for a patient with the given phn
        for patient in self.patients:
            if patient.phn == phn:
                return patient
        return None

    # Update the information for a given phn
    def update_patient(self, new_phn, pat):
        # If user is logged in and the patient exists in the database, iterate through the patients and check if
        # the phn already exists, if so, return False
        # Iterate through the patients otherwise, and set the updated info for the particular patient given the phn.
        for patient in self.patients:
            if (patient.phn == new_phn and patient.phn != pat.phn):  # Ensure we are not comparing the same patient
                raise IllegalOperationException()
        for patient in self.patients:
            if (patient.phn == pat.phn):
                patient.phn = new_phn
                patient.name = pat.name
                patient.birth_date = pat.birth_date
                patient.phone = pat.phone
                patient.email = pat.email
                patient.address = pat.address
                if self.autosave:
                    self.save_patients()
                return True
        return False

    # Create an empty list and store the patients that match the name (fully, or partially), and return that list
    def retrieve_patients(self, name):
        # patients_list = []
        # If logged in, iterate through the patients and split the name into first and last, check if the
        # name given matches either the first or last or full name, if so, append it to patients_list.
        # Returns the patients_list containing the patients with matching names.
        # for patient in self.patients:
        #     first_name = patient.name.split()[0]
        #     last_name = patient.name.split()[-1]
        #     if (first_name == name or last_name == name or patient.name == name):
        #         patients_list.append(patient)
        # return patients_list
        retrieved_patients = []
        for patient in self.patients:
            if name in patient.name:
                retrieved_patients.append(patient)
        return retrieved_patients

    #Delete a patient by PHN if found, save if autosave is enabled, and return True.    
     # If the user is logged in, the patient exists, and the current_patient is not the given patient phn, find the
    # patient and remove him from the patients list. returns True, if successful, False otherwise.
    def delete_patient(self, phn):
        patient = self.search_patient(phn)
        self.patients.remove(patient)
        if self.autosave:
            self.save_patients()
        return True

    # Returns the list of patients if logged in, None otherwise
    def list_patients(self):
        return self.patients
