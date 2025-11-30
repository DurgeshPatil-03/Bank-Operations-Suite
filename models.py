from db import conn
from logger import log


def create_ac(ac_no,ac_type,name,balance,password):
    with conn.cursor() as curs:  
        curs.execute( 
            "INSERT INTO DATA (AC_NO, AC_TYPE, NAME, BALANCE, PASSWORD) VALUES (%s, %s, %s, %s, %s)",
            (ac_no, ac_type, name, balance, password)
        )

    conn.commit()

def check(ac_no):
    with conn.cursor() as curs:
        curs.execute("SELECT * FROM DATA WHERE AC_NO = %s;", (ac_no,))

        result = curs.fetchone()

        if result:
            log(f"{ac_no} is Already Exists")
            print(f"Account number {ac_no} Already exists")
        else:
            log(f"{ac_no} is Created Succesfully")
            ac_type = input("Enter Account Type = ")
            name = input("Enter Account Holders Name = ")
            balance = float(input("Enter Amount for Opening Balance = "))
            password = input("Set pasword for Account = ")
            create_ac(ac_no,ac_type,name,balance,password)       

def list_accounts():
    print("\n"+"-"*50)
    print("ALL ACCOUNTS DATA".center(50," "))
    print("-"*50)

    with conn.cursor() as curs:
        curs.execute("SELECT * FROM DATA;")
        count = 1
        for row in curs:
            print(f"Customer No          : {count}")
            print(f"Account Number       : {row[0]}")
            print(f"Account Type         : {row[1]}")
            print(f"Account Holders Name : {row[2]}")
            print(f"Available Balance    : {row[3]}")
            print(f"Account Password     : {row[4]}")
            print("-"*50)
            count += 1

def show_ac_details(ac_no):
    print("\n"+"-"*50)

    with conn.cursor() as curs:
        curs.execute("SELECT * FROM DATA WHERE AC_NO = %s;", (ac_no,))
        for row in curs:
            print(f"Account Number       : { row[0] }")
            print(f"Account Type         : { row[1] }")
            print(f"Account Holders Name : { row[2] }")
            print(f"Available Balance    : { row[3] }")
            print(f"Account Password     : { row[4] }")
            print("-"*50)
            break
        else:
            print("Entered Account number not Exist or Wrong Account No.")
            print("-"*50)

def name_update(ac_no,name):
    with conn.cursor() as curs:
        curs.execute("UPDATE DATA SET NAME = %s WHERE AC_NO = %s;", (name, ac_no))
        print("-"*50)
        print("--Name Updated Successfully--")
        print("-"*50)

    conn.commit()

def ac_typ_update(ac_no,ac_type):
    with conn.cursor() as curs:
        curs.execute("UPDATE DATA SET AC_TYPE = %s WHERE AC_NO = %s;", (ac_type, ac_no))
        print("-"*50)
        print("--Account Type Updated Succesfully--")
        print("-"*50)

    conn.commit()

def reset_password(ac_no,password):
    with conn.cursor() as curs:
        curs.execute("UPDATE DATA SET PASSWORD = %s WHERE AC_NO = %s;", (password, ac_no))
        print("-"*50)
        print("--Password Reseted Succesfully--")
        print("-"*50)

    conn.commit()

def show_balance( ac_no ):
    with conn.cursor() as curs:
        curs.execute("SELECT BALANCE FROM DATA WHERE AC_NO = %s;", (ac_no,))
        for row in curs:
            print("-"*50)
            print(f"Available Balance in your Account is { row[0] }")
        print("-"*50)

def deposite(ac_no,amount):
    with conn.cursor() as curs:
        curs.execute("UPDATE DATA SET BALANCE = (BALANCE + %s) WHERE AC_NO = %s;", (amount, ac_no))
        print("-"*50)
        print(f"{amount} Rupees Deposited In Your Account Succesfully")
        print("-"*50)

    conn.commit()
    
def widraw(ac_no,amount):
    with conn.cursor() as curs:
        curs.execute("UPDATE DATA SET BALANCE = (BALANCE - %s) WHERE AC_NO = %s;", (amount, ac_no))
        print("-"*50)
        print(f"{amount} Rupees Widrawen from Your Account Succesfully")
        print("-"*50)

    conn.commit()

def delete_ac(ac_no):
    with conn.cursor() as curs:
        curs.execute("DELETE FROM DATA WHERE AC_NO = %s", (ac_no,))
        print("-"*50)
        print(f"Account: {ac_no} Closed Succesfully")
        print("-"*50)