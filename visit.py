import patient_utility
import doctor_utility
import doctor
import patient
import pandas as pd
import mysql.connector
import datetime

class visit:
    def __init__(self,visit_id= None,patient_id=None,doctor_id=None,visit_date = None,symptoms = None,medication = None):
        self.visit_id = visit_id
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        #if visit_date is not None:
         #   self.visit_date = visit_date
        #else:
        self.visit_date = datetime.datetime.now().strftime("%Y-%m-%d")
        self.symptoms = symptoms
        self.medication = medication

    
    def input_visit_details(self):
        self.patient_id = int(input("enter patient id : "))
        self.doctor_id = int(input("enter doctor id : "))
        #self.visit_date = input("enter visit date : ")
        self.symptoms = input("enter symptoms (or leave blank): ") or None
        self.medication = input("enter medication (or leave blank): ") or None

    

