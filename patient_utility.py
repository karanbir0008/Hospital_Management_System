import patient
import mysql.connector
import pandas as pd
import os

user = os.environ.get("DB_USER") 
password = os.environ.get("DB_PASSWORD") 
class patient_utility:
     # to make connection
    def __init__(self):
        try:
            self.conn =  mysql.connector.connect(
                host="localhost",
                user=user,
                password=password,
                database="doctor_patient_app"
            )
            self.cursor = self.conn.cursor()
        except:
            print("there was an error in connecting to database")

    # to close connection
    def close_connection(self):
        self.cursor.close()
        self.conn.close()

    # to add new patient
    def add_new_patient_to_db(self):
        new_patient = patient.patient()
        new_patient.input_patient_details()

        sql_query = '''insert into patients(name,age,gender,phone_no,email)
         values(%s,%s,%s,%s,%s) '''
        
        values = (new_patient.name,new_patient.age,new_patient.gender,new_patient.phone,new_patient.email)

        self.cursor.execute(sql_query,values)
        self.conn.commit()
        new_patient.patient_id = self.cursor.lastrowid
        print(f"the patient_code of the patient is : PA{new_patient.patient_id:05d}")
        new_patient.patient_code = f"PA{new_patient.patient_id:05d}"
        # update patient_code
        sql_query2 = "update patients set patient_code = %s where patient_id = %s"
        values = (new_patient.patient_code,new_patient.patient_id)
        self.cursor.execute(sql_query2,values)
        self.conn.commit()

    # check if patient exists
    def check_if_patient_exists(self,patient_id):
        sql_query = "select * from patients where patient_id = %s"
        self.cursor.execute(sql_query,(patient_id,))
        result = self.cursor.fetchone()
        if result is not None:
            return True
        else:
            return False
        
     # to print all the patients   
    def list_all_patient(self):
        df = pd.read_sql("SELECT * FROM patients ORDER BY name", self.conn)
        print(df)
       

    # find patient by patient code
    def find_patient_by_code(self):
        df = pd.read_sql("select * from patients", self.conn)
        given_patient_code = input("please enter the patient code : ")
        result =  df.query("patient_code == @given_patient_code")
        if result.empty:
            print("there is no patient of such code")
        else:
            print(result)

    #find patient by patient id
    def find_patient_by_id(self):
        df = pd.read_sql("select * from patients", self.conn)
        try:
            given_patient_id = int(input("please enter the patient id : "))
            result =  df.query("patient_id == @given_patient_id")
            if result.empty:
                print("there is no patient of such id")
            else:
                print(result)
        except ValueError:
            print("enter valid patient id")

    # to delete a patient from database
    def in_delete_patient(self,given_patient_id):
        sql_query ="delete from patients where patient_id = %s"
        self.cursor.execute(sql_query,(given_patient_id,))
        self.conn.commit()

    # to update patient details
    def update_details(self, patient_id):

        def update_phone_no():
            new_phone_no = input("Enter new phone number: ")
            sql_query = "UPDATE patients SET phone_no = %s WHERE patient_id = %s"
            self.cursor.execute(sql_query, (new_phone_no, patient_id))
            self.conn.commit()
            print("Phone number updated successfully.")

        def update_age():
            new_age = input("Enter new age: ")
            sql_query = "UPDATE patients SET age = %s WHERE patient_id = %s"
            self.cursor.execute(sql_query, (new_age, patient_id))
            self.conn.commit()
            print("Age updated successfully.")

        def update_email():
            new_email = input("Enter new email: ")
            sql_query = "UPDATE patients SET email = %s WHERE patient_id = %s"
            self.cursor.execute(sql_query, (new_email, patient_id))
            self.conn.commit()
            print("Email updated successfully.")

        while True:
            print("\nWhat do you want to update?")
            print("1. Phone number")
            print("2. Age")
            print("3. Email")
            print("4. Exit")

            choice = input("Enter your choice (1-4): ").strip()
            if choice == "1":
                update_phone_no()
            elif choice == "2":
                update_age()
            elif choice == "3":
                update_email()
            elif choice == "4":
                break
            else:
                print("Invalid option. Please try again.")

        

