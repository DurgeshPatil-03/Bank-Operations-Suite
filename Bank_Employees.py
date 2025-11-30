# import mysql.connector as mconnect
from db import conn


def create_new_emp():
    with conn.cursor() as curs:
        emp_id = int(input("Enter Employee ID = "))
        name = input("Enter Full Name of Employee = ")
        us_name = input("Enter User Name = ")
        password = input("Enter Password = ")
        dob = input("Enter Date of Birth (YYYY-MM-DD) = ")
        curs.execute("INSERT INTO EMPLOYEE VALUES(%s, %s, %s, %s, %s);", 
                    (emp_id, name, us_name, password, dob))
        
    conn.commit()

def emp_info():
    with conn.cursor() as curs:
        emp_id = int(input("Enter Employee ID = "))

        curs.execute("SELECT * FROM EMPLOYEE WHERE EMP_ID = %s;", (emp_id,))
        for row in curs:
            print(f"Employee ID : {row[0]}")
            print(f"Employee Name : {row[1]}")
            print(f"User Name : {row[2]}")
            print(f"Password : {row[3]}")
            print(f"Date of Birth : {row[4]}")


def check_info(identity,password):
    with conn.cursor() as curs:
        curs.execute("SELECT 1 FROM EMPLOYEE WHERE USERNAME = %s AND PASSWORD = %s;", (identity, password))

        result = curs.fetchone()
        if result:
            print(f"{identity} login Succesfully")
            return True        
        else:
            print("Worng ID or Passwor")
            return False

def menu():
    while True:
        ch = int(input("\n1.Create New Employee ID\n2.Check Existing Employee Details\n3.Exit\nEnter Your Choice = "))
        match ch:
            case 1:
                create_new_emp()

            case 2:
                emp_info()

            case 3:
                print("Exitting..........!")
                break

            case _:
                print("Invalid Choice")

