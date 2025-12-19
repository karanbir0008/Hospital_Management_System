import mysql.connector
import tables

class patient:
    def __init__(self, patient_id=None,patient_code = None, name= None, age = None, gender = None, phone=None, email=None):
        self.patient_id = patient_id 
        if patient_id is not None:
            self.patient_code = f"PA{patient_id:05d}"
        else:
            self.patient_code = None 
        self.name = name
        self.age = age
        self.gender = gender
        self.phone = phone                 
        self.email = email                 


    def input_patient_details(self):
        self.name = input("enter your name : ").strip()
        self.age = input("enter your age : ").strip()
        self.gender = input("enter your gender (M,F,O) : ").strip().upper()
        self.phone = input("enter your phone : ").strip()
        email_option = input("do you want to enter your email ? give Y or N : ").strip().upper()
        if email_option == "Y":
            self.email = input("enter your email : ").strip()
    

    