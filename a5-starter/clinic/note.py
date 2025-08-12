#! /usr/bin/env python3
import datetime

class Note:
    
    def __init__(self, code, text):
        # Assign code, text and timestamp when intializing
        self.code = code
        self.text = text
        self.timestamp = datetime.datetime.now()
        
    
    # checks equality of code and text for a given other instance of the object
    def __eq__(self, other):
        if isinstance(other, Note):
            return self.code == other.code and self.text == other.text
        else:
            return False

    def __getitem__(self, num):
        return [self][num-1]

    def __repr__(self):
        return f"Note(code={self.code}, text='{self.text}')"










