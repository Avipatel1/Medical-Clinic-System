from unittest import TestCase
from unittest import main
from clinic.note import *

class PatientTests(TestCase):
    
    def test_notes(self):
        note_1 = Note(1, "Patient comes with headache and high blood pressure.")
        note_2 = Note(2, "Patient complains of a strong headache on the back of neck.")
        note_3 = Note(3, "Patient says high BP is controlled, 120x80 in general.")

        # Test the __eq__ of notes
        self.assertEqual(note_1, note_1, "Patients are not equal, they should be")
        self.assertEqual(note_2, note_2, "Patients are not equal, they should be")
        self.assertEqual(note_3, note_3, "Patients are not equal, they should be") 
        
        self.assertNotEqual(note_1, note_2, "Patients are equal, they shouldn't be")
        self.assertNotEqual(note_1, note_3, "Patients are equal, they shouldn't be")
        self.assertNotEqual(note_2, note_3, "Patients are equal, they shouldn't be")


if __name__ == '__main__':
    unittest.main()












