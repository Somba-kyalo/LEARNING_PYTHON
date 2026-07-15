class Patient:
    def __init__(self, patient_id, name, age, gender, disease):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.gender = gender
        self.disease = disease

    def display(self):
        print(f"Patient ID : {self.patient_id}")
        print(f"Name       : {self.name}")
        print(f"Age        : {self.age}")
        print(f"Gender     : {self.gender}")
        print(f"Disease    : {self.disease}")
        print("-" * 40)


class HospitalManagementSystem:
    def __init__(self):
        self.patients = {}

    def add_patient(self):
        patient_id = input("Enter Patient ID: ")

        if patient_id in self.patients:
            print("Patient ID already exists.")
            return

        name = input("Enter Name: ")
        age = input("Enter Age: ")
        gender = input("Enter Gender: ")
        disease = input("Enter Disease: ")

        patient = Patient(patient_id, name, age, gender, disease)
        self.patients[patient_id] = patient

        print("Patient added successfully.")

    def view_patients(self):
        if not self.patients:
            print("No patient records found.")
            return

        print("\nPATIENT RECORDS")
        print("=" * 40)

        for patient in self.patients.values():
            patient.display()

    def search_patient(self):
        patient_id = input("Enter Patient ID: ")

        if patient_id in self.patients:
            self.patients[patient_id].display()
        else:
            print("Patient not found.")

    def update_patient(self):
        patient_id = input("Enter Patient ID: ")

        if patient_id not in self.patients:
            print("Patient not found.")
            return

        patient = self.patients[patient_id]

        patient.name = input("Enter New Name: ")
        patient.age = input("Enter New Age: ")
        patient.gender = input("Enter New Gender: ")
        patient.disease = input("Enter New Disease: ")

        print("Patient information updated successfully.")

    def delete_patient(self):
        patient_id = input("Enter Patient ID: ")

        if patient_id in self.patients:
            del self.patients[patient_id]
            print("Patient deleted successfully.")
        else:
            print("Patient not found.")

    def menu(self):
        while True:
            print("\n")
            print("=" * 50)
            print("     HOSPITAL MANAGEMENT SYSTEM")
            print("=" * 50)
            print("1. Add Patient")
            print("2. View All Patients")
            print("3. Search Patient")
            print("4. Update Patient")
            print("5. Delete Patient")
            print("6. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.add_patient()

            elif choice == "2":
                self.view_patients()

            elif choice == "3":
                self.search_patient()

            elif choice == "4":
                self.update_patient()

            elif choice == "5":
                self.delete_patient()

            elif choice == "6":
                print("Thank you for using the Hospital Management System.")
                break

            else:
                print("Invalid choice. Please try again.")


if __name__ == "__main__":
    hospital = HospitalManagementSystem()
    hospital.menu()