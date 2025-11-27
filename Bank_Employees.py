import mysql.connector as mconnect


def new_emp():
    conn = mconnect.connect(host = "localhost",user = "root",password = "root",database = "project")
    curs = conn.cursor()
    emp_id = int(input("Enter Employee ID = "))
    name = input("Enter Full Name of Employee = ")
    us_name = input("Enter User Name = ")
    password = input("Enter Password = ")
    dob = input("Enter Date of Birth (YYYY-MM-DD) = ")
    curs.execute(f"INSERT INTO EMPLOYEE VALUES({emp_id},'{name}','{us_name}','{password}','{dob}');")
    conn.commit()
    curs.close()
    conn.close()

def emp_info():
    conn = mconnect.connect(host = "localhost",user = "root",password = "root",database = "project")
    curs = conn.cursor()
    emp_id = int(input("Enter Employee ID = "))
    curs.execute(f"SELECT * FROM EMPLOYEE WHERE EMP_ID = {emp_id};")
    for row in curs:
        print(f"Employee ID : {row[0]}")
        print(f"Employee Name : {row[1]}")
        print(f"User Name : {row[2]}")
        print(f"Password : {row[3]}")
        print(f"Date of Birth : {row[4]}")
    curs.close()
    conn.close()

def check_info(identity,password):
    conn = mconnect.connect(host = "localhost",user = "root",password = "root",database = "project")
    curs = conn.cursor()
    curs.execute(f"SELECT USERNAME,PASSWORD FROM EMPLOYEE;")
    for row in curs:
        if identity == row[0] and password == row[1]:
            print("Login Succesfully")
            return True
            break

        elif identity != row[0]:
            print("Wrong ID try Again\n")
            return False
            break

        elif password != row[1]:
            print("Wrong Password Try Again\n")
            return False
            break

def menu():
    while True:
        ch = int(input("\n1.Create New Employee ID\n2.Check Existing Employee Details\n3.Exit\nEnter Your Choice = "))
        match ch:
            case 1:
                new_emp()

            case 2:
                emp_info()

            case 3:
                print("Exitting..........!")
                break

            case _:
                print("Invalid Choice")

