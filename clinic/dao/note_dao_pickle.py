import os
import pickle
from clinic.patient_record import PatientRecord
import datetime
from clinic.exception.invalid_login_exception import InvalidLoginException
from clinic.exception.duplicate_login_exception import DuplicateLoginException
from clinic.exception.invalid_logout_exception import InvalidLogoutException
from clinic.exception.illegal_access_exception import IllegalAccessException
from clinic.exception.illegal_operation_exception import IllegalOperationException
from clinic.exception.no_current_patient_exception import NoCurrentPatientException
from clinic.dao.note_dao import NoteDAO
from clinic.note import Note
#Data Access Object for handling patient notes using pickle serialization.
class NoteDAOPickle(NoteDAO):
    def __init__(self, phn, autosave=False):
        self.phn = phn
        self.notes = []
        self.patientrecord = PatientRecord(autosave)
        self.autosave = autosave
        #if self.autosave:
        self.load_notes()

    def load_notes(self):
    #Load notes from a pickle file if it exists and update the counter for note codes
        # Construct the file path for the patient's notes
        record_file_path = f'clinic/records/{self.phn}.dat'
        if os.path.exists(record_file_path):
            with open(record_file_path, 'rb') as file:
                self.notes = pickle.load(file)
                # Update the counter to be one more than the highest note code
                #if self.notes:
                 #   self.patientrecord.counter = max(note.code for note in self.notes) + 1
                #else:
                 #   self.patientrecord.counter = 0
                if self.notes:
                    max_code = max(note.code for note in self.notes)
                    self.patientrecord.set_counter(max_code)
                else:
                    self.patientrecord.set_counter(0)
        else:
            self.notes = []
            self.patientrecord.counter = 0

    def save_notes(self):
        # Construct the file path for the patient's notes
        record_file_path = f'clinic/records/{self.phn}.dat'
        with open(record_file_path, 'wb') as file:
            pickle.dump(self.notes, file)
    #Search for a note by its code number and return it if found
    def search_note(self, num):
        for note in self.notes:
            if note.code == num:
                return note
        return None

    #Create a new note with the given text, save it if autosave is enabled, and return the note.
    def create_note(self, text):
        code = self.patientrecord.increment()
        note = Note(code, text)
        self.notes.append(note)
        #if self.autosave:
        self.save_notes()
        return note

    def retrieve_notes(self, string):
        retrieved_notes = []
        # Iterate through the notes and append to note to the retrieved_notes list if it contains the given string.
        for note in self.notes:
            # strip the note text to seperate all words and remove the period (.)
            strip_note = note.text.replace(".","").split()
            # Use the words in the strip_note list, and if the given string is in word, append it to retrieved_notes.
            for word in strip_note:
                if (string in word):
                    retrieved_notes.append(note)
        return retrieved_notes
    #Update an existing note's text and timestamp, then save if autosave is enabled.
    def update_note(self, code, string):
        if (self.search_note(code) is None):
            return False
        else:
            note = self.search_note(code)
            #note.code = code
            note.text = string
            note.timestamp = datetime.datetime.now()
            #if self.autosave:
            self.save_notes()
            return True

    
    def delete_note(self, code):
    #Delete a note by code, decrement the counter, save if autosave is enabled, and return True.
        if (self.search_note(code) is None):
            return False
        else:
            note = self.search_note(code)
            self.notes.remove(note)
            self.patientrecord.decrement()
            #if self.autosave:
            self.save_notes()
            return True

    def list_notes(self):
        return self.notes[::-1]
