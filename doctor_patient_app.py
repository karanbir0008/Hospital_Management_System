import patient_utility
import doctor_utility
import visit_utility
import pandas as pd

class  DoctorPatientApp:
    def __init__(self):
        self.patient_util= patient_utility.patient_utility()
        self.doctor_util = doctor_utility.doctor_utility()
        self.visit_util = visit_utility.visit_utility()

    def main_menu(self):
        while True:
            print("^^^^^^^^^^^^^^^^^^^^MENU^^^^^^^^^^^^^^^^^^^^^^")
            print("1. doctor menu")
            print("2. patient menu")
            print("3. visit menu")
            print("4. exit")
            print("^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^")

            choice = input("enter a choice : ")
            if choice == "1":
                self.doctor_menu()
            elif choice == "2":
                self.patient_menu()
            elif choice == "3":
                self.visit_menu()
            elif choice == "4":
                print("Exiting application...")
                break
            else:
                print("Invalid choice. Try again.")

    def patient_menu(self):
        while True:
            print("\n--- Patient Menu ---")
            print("1. Add New Patient")
            print("2. Find Patient by ID")
            print("3. Find Patient by Code")
            print("4. Update Patient Details")
            print("5. Delete Patient")
            print("6. List All Patients")
            print("7. Back to Main Menu")

            choice = input("Enter your choice: ").strip()
            if choice == "1":
                self.patient_util.add_new_patient_to_db()
            elif choice == "2":
                self.patient_util.find_patient_by_id()
            elif choice == "3":
                self.patient_util.find_patient_by_code()
            elif choice == "4":
                try:
                    patient_id = int(input("Enter patient ID: "))
                    self.patient_util.update_details(patient_id)
                except ValueError:
                    print("Invalid ID format.")
            elif choice == "5":
                try:
                    patient_id = int(input("Enter patient ID: "))
                    self.patient_util.in_delete_patient(patient_id)
                except ValueError:
                    print("Invalid ID format.")
            elif choice == "6":
                self.patient_util.list_all_patient()
            elif choice == "7":
                break
            else:
                print("Invalid choice. Try again.")      

    def doctor_menu(self):
        while True:
            print("\n--- Doctor Menu ---")
            print("1. Add New Doctor")
            print("2. Find Doctor by ID")
            print("3. Find Doctor by Code")
            print("4. Update Doctor Availability")
            print("5. Update Doctor Details")
            print("6. List All Doctors")
            print("7. Show Available Doctors")
            print("8. Back to Main Menu")

            choice = input("Enter your choice: ").strip()
            if choice == "1":
                self.doctor_util.add_new_doctor_to_db()
            elif choice == "2":
                self.doctor_util.find_doctor_by_id()
            elif choice == "3":
                self.doctor_util.find_doctor_by_code()
            elif choice == "4":
                doctor_code = input("Enter doctor code: ")
                self.doctor_util.update_availability(doctor_code)
            elif choice == "5":
                try:
                    doctor_id = int(input("Enter doctor ID: "))
                    self.doctor_util.update_details(doctor_id)
                except ValueError:
                    print("Invalid ID format.")
            elif choice == "6":
                self.doctor_util.print_all_doctors()
            elif choice == "7":
                self.doctor_util.show_available_doctors()
            elif choice == "8":
                break
            else:
                print("Invalid choice. Try again.")


    def visit_menu(self):
        while True:
            print("\n--- Visit Menu ---")
            print("1. Add New Visit")
            print("2. Add Symptoms to Visit")
            print("3. Add Medication to Visit")
            print("4. Back to Main Menu")

            choice = input("Enter your choice: ").strip()
            if choice == "1":
                self.visit_util.add_visit_to_database()
            elif choice == "2":
                try:
                    visit_id = int(input("Enter visit ID: "))
                    self.visit_util.add_symptoms(visit_id)
                except ValueError:
                    print("Invalid visit ID.")
            elif choice == "3":
                try:
                    visit_id = int(input("Enter visit ID: "))
                    self.visit_util.add_medication(visit_id)
                except ValueError:
                    print("Invalid visit ID.")
            elif choice == "4":
                break
            else:
                print("Invalid choice. Try again.")      


app = DoctorPatientApp()
app.main_menu()