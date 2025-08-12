#! /usr/bin/env python3
import tests
from clinic.patient_record import PatientRecord
class Patient(object):
    
    def __init__(self, phn, name, birth_date, phone, email, address, autosave=False):
        # Assign the relevant attributes
        self.phn = phn
        self.name = name
        self.birth_date = birth_date
        self.phone = phone
        self.email = email
        self.address = address 
        self.autosave = autosave

    # return the string representation of all the attributes
    def __str__(self):
        return (f"Patient Info:\n"
                f"PHN: {self.phn}\n"
                f"Name: {self.name}\n"
                f"Birth Date: {self.birth_date}\n"
                f"Phone: {self.phone}\n"
                f"Email: {self.email}\n"
                f"Address: {self.address}")
    
 
    def __getitem__(self, index):
        return [self][index]

    # Compare equality of two patient objects by comparing the individual attributes
    def __eq__(self, other):
        # Check if `other` is an instance of Patient and compare relevant attributes
        if isinstance(other, Patient):
            return (self.phn == other.phn and
                    self.name == other.name and
                    self.birth_date == other.birth_date and
                    self.phone == other.phone and
                    self.email == other.email and
                    self.address == other.address)
        return False


