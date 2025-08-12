import json
from clinic.patient import Patient

class PatientDecoder(json.JSONDecoder):
    def __init__(self):
        super().__init__(object_hook=self.decode_patient)
    # If given a phn, return the proper Patient object with its appropriate attributes.
    def decode_patient(self, obj):
        if 'phn' in obj:  # Check for patient-specific attribute to ensure proper decoding
            return Patient(obj['phn'], obj['name'], obj['birth_date'], obj['phone'], obj['email'], obj['address'])
        return obj

