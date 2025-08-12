#! /usr/bin/env python3
from clinic.note import Note

class PatientRecord:
    
    def __init__(self, autosave=False):
        # Initialize the autocounter for a patient_record instance to 0
        self.autocounter = 0
        self.autosave = autosave

    # increments the autocounter by 1
    def increment(self):
        self.autocounter += 1
        return self.autocounter

    # decrements the autocounter by 1
    def decrement(self):
        self.autocounter -= 1
        return self.autocounter
    
    def set_counter(self, value):
        self.autocounter = value












