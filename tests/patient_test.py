from unittest import TestCase
from unittest import main
from clinic.patient import *

class PatientTests(TestCase):

            
    def test_patients(self):
        # Create a few patients to
        patient_1 = Patient(9790012000, "John Doe", "2000-10-10", "250 203 1010", "john.doe@gmail.com", "300 Moss St, Victoria")
        patient_2 = Patient(9790014444, "Mary Doe", "1995-07-01", "250 203 2020", "mary.doe@gmail.com", "300 Moss St, Victoria")
        patient_3 = Patient(9792225555, "Joe Hancock", "1990-01-15", "278 456 7890", "john.hancock@outlook.com", "5000 Douglas St, Saanich")
        # Test when patients strings are not equal
        self.assertNotEqual(str(patient_1), str(patient_2), "Patients are equal when they shouldn't be")
        self.assertNotEqual(str(patient_1), str(patient_3), "Patients are equal when they shouldn't be")
        self.assertNotEqual(str(patient_2), str(patient_3), "Patients are equal when they shouldn't be")
        
        # Test when patients strings are equal 
        self.assertEqual(str(patient_1), str(patient_1), "Patients are not equal, they should be")
        self.assertEqual(str(patient_2), str(patient_2), "Patients are not equal, they should be")
        self.assertEqual(str(patient_3), str(patient_3), "Patients are not equal, they should be")
        
        # Test the __eq__ of patients
        self.assertEqual(patient_1, patient_1, "Patients are not equal, they should be")
        self.assertEqual(patient_2, patient_2, "Patients are not equal, they should be")
        self.assertEqual(patient_3, patient_3, "Patients are not equal, they should be")
        
        

if __name__ == '__main__': 
    unittest.main() 






