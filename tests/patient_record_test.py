from unittest import TestCase
from unittest import main
from clinic.patient_record import *

class PatientRecordTests(TestCase):

    def setUp(self):
        self.patientrecord = PatientRecord()
        
    def test_patient_record(self):
        # Test the increment and decrement functions in patient_record class using a for loop to test both functions
        # n times. You can change n to whatever integer.
        n = 100
        for i in range(1,n):
            self.assertEqual(self.patientrecord.increment(), i, f"Counter should be equal to {i}")
        
        for i in range(n,0):
            self.assertEqual(self.patientrecord.decrement(), i, f"Counter should be equal to {i}")

if __name__ == '__main__':
    unittest.main()













