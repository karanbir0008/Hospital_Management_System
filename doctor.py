import mysql.connector

class doctor:
    def __init__(self, doctor_id=None,doctor_code = None, name=None, specialization=None,availability = None, phone=None, email=None):
        self.doctor_id = doctor_id
        self.doctor_code = doctor_code or (f"DR{self.doctor_id:05d}" if self.doctor_id is not None else None)
        self.name = name
        self.specialization = specialization
        self.availability = availability
        self.phone = phone
        self.email = email

    def input_doctor_details(self):
        self.name = input("Enter doctor's name: ").strip()
        self.specialization = input("Enter specialization: ").strip()
        self.availability = input("is the doctor available. Enter Y or N : ").strip().upper()
        self.phone = input("Enter phone: ").strip()
        self.email = input("Enter email: ").strip()
        

   