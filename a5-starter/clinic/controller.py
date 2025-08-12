#! /usr/bin/env python3
import os
import json
import pickle
import hashlib
import tests
from clinic.patient import Patient
from clinic.patient_record import PatientRecord
from clinic.note import Note
import datetime
from clinic.exception.invalid_login_exception import InvalidLoginException
from clinic.exception.duplicate_login_exception import DuplicateLoginException
from clinic.exception.invalid_logout_exception import InvalidLogoutException
from clinic.exception.illegal_access_exception import IllegalAccessException
from clinic.exception.illegal_operation_exception import IllegalOperationException
from clinic.exception.no_current_patient_exception import NoCurrentPatientException
from clinic.dao.patient_dao import PatientDAO
from clinic.dao.note_dao import NoteDAO
from clinic.dao.patient_encoder import PatientEncoder
from clinic.dao.patient_decoder import PatientDecoder
from clinic.dao.patient_dao_json import PatientDAOJSON
from clinic.dao.note_dao_pickle import NoteDAOPickle


class Controller:
    def __init__(self, autosave=False):
        # Initialize patient_record, create empty lists for notes and patients, set current_patient to None, create
        # dictionary to store the valid user and password, and set logged to False.
        self.autosave = autosave
        self.patient_dao = PatientDAOJSON(autosave)
        self.current_patient = None
        self.logged = False
        self.valid_userpass = self.load_users()
        self.note_dao = NoteDAOPickle(autosave)


    def load_users(self):
        users = {}
        # TODO: complete the load_users method. To do so:
        # Read the data from the file users.txt and fill out the users dictionary
        # with each username as the key and each password hash as the value 
        with open("clinic/users.txt", "r") as file:
            for line in file:
                current = line.split(',')
                users[current[0]] = current[1].strip()
        return users


       # this function takes a username and a password and logs in the user if credentials are correct and not already logged in. Returns False if already logged in.
    def get_password_hash(self, password):
        # Learn a bit about password hashes by reading this code
        encoded_password = password.encode('utf-8')     # Convert the password to bytes
        hash_object = hashlib.sha256(encoded_password)      # Choose a hashing algorithm (e.g., SHA-256)
        hex_dig = hash_object.hexdigest()       # Get the hexadecimal digest of the hashed password
        return hex_dig

    def login(self, user, password):
        if self.logged:
            raise DuplicateLoginException()
        if user in self.valid_userpass:
            password_hash = self.get_password_hash(password)
            if self.valid_userpass[user] == password_hash:
                self.logged = True
                return True
            else:
                raise InvalidLoginException()
        else:
            raise InvalidLoginException()

    # If the user is not already logged out, log them out.
    def logout(self):
        if not self.logged:
            raise InvalidLogoutException()

        self.logged = False
        return True

    # This function returns whether the user is logged in or not (true or false)
    def is_logged(self):
        return self.logged

    # Create a patient and append it to the patients list
    def create_patient(self, phn, name, birth_date, phone, email, address):
        if self.logged == False:
            raise IllegalAccessException()
        if self.search_patient(phn) is not None:
            raise IllegalOperationException()
        patient = Patient(phn, name, birth_date, phone, email, address, self.autosave)
        return self.patient_dao.create_patient(patient)

    def search_patient(self, phn):
        # Iterates through the patients list and checks for a patient with the given phn
        if self.logged == False:
            raise IllegalAccessException()
        return self.patient_dao.search_patient(phn)

    # Create an empty list and store the patients that match the name (fully, or partially), and return that list
    def retrieve_patients(self, name):
        if self.logged == False:
            raise IllegalAccessException()
        if (self.is_logged() == True):
            return self.patient_dao.retrieve_patients(name)
    
    # Update the information for a given phn
    def update_patient(self, phn, new_phn, name, birth_date, phone, email, address):
        if self.logged == False:
            raise IllegalAccessException()
        if self.patient_dao.search_patient(phn) is None:
            raise IllegalOperationException()
        # If user is logged in and the patient exists in the database, iterate through the patients and check if
        # the phn already exists, if so, return False
        if (self.is_logged() == True and self.patient_dao.search_patient(phn) is not None):
            if (self.current_patient is not None):
                if (self.current_patient.phn == phn):
                    raise IllegalOperationException()
        patient = Patient(phn, name, birth_date, phone, email, address, self.autosave)
        return self.patient_dao.update_patient(new_phn, patient)
    
    # If the user is logged in, the patient exists, and the current_patient is not the given patient phn, find the
    # patient and remove him from the patients list. returns True, if successful, False otherwise.
    def delete_patient(self, phn):
        #return self.patient_dao.delete_patient(phn)
        if (self.is_logged() == False):
            raise IllegalAccessException()
        if (self.search_patient(phn) is None):
            raise IllegalOperationException()
        if (self.current_patient is not None):
            if (self.current_patient.phn == phn):
                raise IllegalOperationException()
        elif (self.is_logged() == True):
            return self.patient_dao.delete_patient(phn)
    
    # Returns the list of patients if logged in, None otherwise
    def list_patients(self):
        #return self.patient_dao.list_patients()
        if (self.is_logged() == False):
            raise IllegalAccessException()
        else:
            return self.patient_dao.list_patients()
   
    # sets the current_patient to the given patient phn
    def set_current_patient(self, phn):
        if self.search_patient(phn) is None:
            raise IllegalOperationException()
        self.current_patient = self.search_patient(phn)
        self.note_dao = NoteDAOPickle(phn, self.autosave)

    # sets the current_patient to None
    def unset_current_patient(self):
        if (self.is_logged() == False):
            raise IllegalAccessException()
        self.current_patient = None
        self.note_dao = NoteDAOPickle(self.autosave)

    # If user is logged in return the current_patient, None otherwise
    def get_current_patient(self):
        if (self.is_logged() == False):
            raise IllegalAccessException()
        else:
            return self.current_patient
    
    # If user is logged in and current_patient is set then create a Note with the given text.
    # Use the patient_record instance to increment the autocounter and set the code to the counter.
    # The timestamp is automatically set in the patient_record class with the current time.
    def create_note(self, text):
        if self.is_logged() == False:
            raise IllegalAccessException()
        if self.current_patient is None:
            raise NoCurrentPatientException()
        return self.note_dao.create_note(text)

    # Iterate through the notes and if the note code is equal to num, return that note
    def search_note(self, num):
        if self.logged == False:
            raise IllegalAccessException()
        if self.current_patient is None:
            raise NoCurrentPatientException()
        return self.note_dao.search_note(num)


    # Create an empty list that stores all the notes that contain the given string. Returns retrieved_notes list.
    def retrieve_notes(self, string):
        if self.is_logged() == False:
            raise IllegalAccessException()
        if self.current_patient is None:
            raise NoCurrentPatientException()
        return self.note_dao.retrieve_notes(string)

    # If user is logged in, current_patient is set, and the note for the code exists, find the note and change the
    # text to the given text and, change the timestamp to the current time.
    def update_note(self, code, string):
        if (self.is_logged() == False):
            raise IllegalAccessException()
        if (self.current_patient is None):
            raise NoCurrentPatientException()
        return self.note_dao.update_note(code, string)


    # If the user is logged in, current_patient is set and the note for the code exists, search for the note and remove
    # it from the notes list, as well as decrement the patientrecord. Returns true if successful
    def delete_note(self, code):
        if (self.is_logged() == False):
            raise IllegalAccessException()
        if (self.current_patient is None):
            raise NoCurrentPatientException()
        return self.note_dao.delete_note(code)

    # If the user is logged in, the patients list isn't empty, and current_patient is set then return the entire list
    # of notes. Return False otherwise
    def list_notes(self):
        if (self.is_logged() == False):
            raise IllegalAccessException()
        if (self.current_patient is None):
            raise NoCurrentPatientException()
        if (self.patient_dao.patients == []):
            return None
        if (self.get_current_patient() is not None):
            return self.note_dao.list_notes()
        else:
            return False


    def __len__(self):
        return self.patient and self.notes

    def __getitem__(self, index):
        return self.patients[index] and self.notes[index]
