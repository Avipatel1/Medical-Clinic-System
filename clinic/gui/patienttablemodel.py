from PyQt6.QtCore import QAbstractTableModel, Qt, QModelIndex

class PatientTableModel(QAbstractTableModel):
    def __init__(self, patients):
        super().__init__()
        self.patients = patients  # A list of patient dictionaries
        self.headers = ["PHN", "Name", "Birth Date", "Phone", "Email", "Address"]

    def rowCount(self, index):
        return len(self.patients)

    def columnCount(self, index):
        return len(self.headers)

    def data(self, index, role):
        if not index.isValid() or role != Qt.ItemDataRole.DisplayRole:
            return None

        patient = self.patients[index.row()]
        column = index.column()

        # Map the data to the appropriate column
        if column == 0:
            return str(patient.phn)  # PHN
        elif column == 1:
            return patient.name  # Name
        elif column == 2:
            return patient.birth_date  # Birth Date
        elif column == 3:
            return patient.phone  # Phone
        elif column == 4:
            return patient.email  # Email
        elif column == 5:
            return patient.address  # Address

        return None
