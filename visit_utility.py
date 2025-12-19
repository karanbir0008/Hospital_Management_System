import patient_utility
import doctor_utility
import doctor
import patient
import pandas as pd
import mysql.connector
import datetime
import visit

class visit_utility:
    # to make connection
    def __init__(self):
        try:
            self.conn =  mysql.connector.connect(
                host="localhost",
                user="root",
                password="karan@1230",
                database="doctor_patient_app"
            )
            self.cursor = self.conn.cursor()
        except:
            print("there was an error in connecting to database")

    # to close connection
    def close_connection(self):
        self.cursor.close()
        self.conn.close()
    
    # add a visit to database
    def add_visit_to_database(self):
        new_visit = visit.visit()
        new_visit.input_visit_details()

        sql_query = "insert into visits(patient_id,doctor_id,visit_date,symptoms,medication) values(%s,%s,%s,%s,%s)"
        values = (new_visit.patient_id,new_visit.doctor_id,new_visit.visit_date,new_visit.symptoms,new_visit.medication)
        self.cursor.execute(sql_query,values)
        self.conn.commit()

        new_visit.visit_id = self.cursor.lastrowid
        print(f"the visit id of new visitor is : {new_visit.visit_id}")

    # add symptoms to a patient
    def add_symptoms(self,visit_id):
        sql1 = "select * from visits where visit_id = %s"
        value = (visit_id,)
        self.cursor.execute(sql1,value)
        result = self.cursor.fetchone()
        if result is None:
            print("enter valid visit id")
            return
        else:
            visible_symptoms = input("enter the symptoms of patient : ")
            sql_query = "update visits set symptoms = %s where visit_id = %s"
            values = (visible_symptoms,visit_id)
            self.cursor.execute(sql_query,values)
            self.conn.commit()
    
    # add medication to a patient
    def add_medication(self,visit_id):
        sql1 = "select * from visits where visit_id = %s"
        value = (visit_id,)
        self.cursor.execute(sql1,value)
        result = self.cursor.fetchone()
        if result is None:
            print("enter valid visit id")
            return
        else:
            patient_medicationn = input("enter the medication for patient : ")
            sql_query = "update visits set medication = %s where visit_id = %s"
            values = (patient_medicationn,visit_id)
            self.cursor.execute(sql_query,values)
            self.conn.commit()

            