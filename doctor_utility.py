import doctor
import mysql.connector
import pandas as pd
import os

user = os.environ.get("DB_USER") 
password = os.environ.get("DB_PASSWORD") 
if not user or not password:
    raise EnvironmentError("Environment variables DB_USER and DB_PASSWORD must be set.")

class doctor_utility:
    # to make a connection
    def __init__(self):
        try:
            self.conn = mysql.connector.connect(
                host="localhost",
                user=user,
                password=password,
                database="doctor_patient_app"
            )
            self.cursor = self.conn.cursor()
        except:
            print("an error occured while connecting to database")
    
    # to close connection
    def close_connection(self):
        self.cursor.close()
        self.conn.close()
    
    # to add new doctor
    def add_new_doctor_to_db(self):
        new_doctor = doctor.doctor()
        new_doctor.input_doctor_details()

        sql_query = '''insert into doctors(name, specialization, phone, email)
                       VALUES (%s, %s, %s, %s)'''
        
        values = (new_doctor.name,new_doctor.specialization,new_doctor.phone,new_doctor.email)

        self.cursor.execute(sql_query,values)
        self.conn.commit()
        new_doctor.doctor_id = self.cursor.lastrowid
        print(f"the doctor id is : {new_doctor.doctor_id}")
        new_doctor.doctor_code = f"DR{new_doctor.doctor_id:05d}"
        print(f"the doctor code of the new doctor is : {new_doctor.doctor_code}")
        
        #update doctor code in database
        sql_query2 = "update doctors set doctor_code = %s where doctor_id = %s"
        values = (new_doctor.doctor_code,new_doctor.doctor_id)
        self.cursor.execute(sql_query2,values)
        self.conn.commit()

    # to check if doctor exists
    def check_if_doctor_exists(self):
        given_id = int(input("enter the given id : "))
        df = pd.read_sql("select * from doctors", self.conn)
        result = df.query("doctor_id == @given_id")
        if not result.empty:
            return True
        else:
            return False
    
    
    # to print all the doctors
    def print_all_doctors(self):
        df = pd.read_sql("select * from doctors", self.conn)
        print(df)
    
    # to find doctor by doctor id
    def find_doctor_by_id(self):
        df = pd.read_sql("select * from doctors", self.conn)
        try:
            given_id = int(input("enter the doctor id : "))
            result =  df.query("doctor_id == @given_id")
            if result.empty:
                print("there is no doctor of such id")
            else:
                print(result)
    
        except:
            print("enter a valid id")
    
    # to find doctor by doctor code
    def find_doctor_by_code(self):
        df = pd.read_sql("select * from doctors", self.conn)
        given_code = input("enter the doctor id : ")
        result = df.query("doctor_code == @given_code")

        if result.empty:
            print("there is no doctor of such code")
        else:
            print(result)

    # update availability of doctor
    def update_availability(self,doctor_code):
        sql_query1 = "select * from doctors where doctor_code = %s"
        self.cursor.execute(sql_query1,(doctor_code,))
        result = self.cursor.fetchone()
        if result is None:
            print("the doctor code is not found")
            return
        else:
            if_available = input("are you available enter Y or N : ").strip().upper()
            if if_available not in ("Y" , "N"):
                print("enter valid input...")
                return
            sql_query = "update doctors set availability = %s where doctor_code = %s"
            values = (if_available,doctor_code)
            self.cursor.execute(sql_query,values)
            self.conn.commit()

    def update_details(self,doctor_id):
        sql_query1 = "select * from doctors where doctor_id = %s"
        self.cursor.execute(sql_query1,(doctor_id,))
        result = self.cursor.fetchone()
        if result is None:
            print("the doctor code is not found")
            return
        else:
            def update_phone():
                new_phone = input("enter new phone number : ")
                sql1 = "update doctors set phone = %s where doctor_id = %s"
                self.cursor.execute(sql1,(new_phone,doctor_id))
                self.conn.commit()
            
            def update_email():
                new_email = input("enter new email : ")
                sql1 = "update doctors set email = %s where doctor_id = %s"
                self.cursor.execute(sql1,(new_email,doctor_id))
                self.conn.commit()
            
            while True:
                print("select any one of the following....")
                print("1. to change phone number")
                print("2. to change email")
                print("3. to exit")
                choice = input("enter your choice : ").strip()
                if choice == "1":
                    update_phone()
                elif choice == "2":
                    update_email()
                elif choice == "3":
                    break
                else:
                    print("the choice is invalid")
    
    def show_available_doctors(self):
        doctor_type = input("enter the specialist type you are searching for : ")
        df = pd.read_sql("select * from doctors where specialization = %s and availability = %s", self.conn ,params=(doctor,"Y"))
        print((df))


                    
            







        

   
        


