import mysql.connector

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="karan@1230",
    database="doctor_patient_app"
)

cursor = conn.cursor()
