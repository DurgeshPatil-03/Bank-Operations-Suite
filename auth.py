#Employee Login Section
from Bank_Employees import check_info
from models import log
from menus import main_menu
import config

def emp_login():
    while True:
        print("-"*50)
        print("EMPLOYEE LOGIN".center(50," "))
        print("-"*50)

        user_name = input("Enter Employee User Name = ")
        password = input("Enter Password = ")

        log(f"Emp_Log-In Attempted | User = {user_name}")
        result = check_info(user_name,password)

        if result:
            config.current_employee = user_name
            log(f"Emp_Log-In Succesfull | User = {user_name}")
            main_menu()
            return
        else:
            log(f"Emp_Log-In Failed | User = {user_name}")
            retry = input("Try again ? (y/n) :")
            if retry.lower() != "y":
                print("Exiting Programm")
                return