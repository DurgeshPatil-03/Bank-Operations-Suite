from logger import log
from models import check, list_accounts, show_ac_details
from models import show_balance, widraw, deposite
from models import name_update, ac_typ_update, reset_password
from models import delete_ac
import config

#Main Menu

def main_menu():
    log("User opened Main Menu")
    print(f"\nEMPLOYEE: {config.current_employee} | MAIN MENU")
    while True:
        ch = int(input("1.Account Servicess\n2.Account transaction\n3.Exit Programs\nEnter Your Choice = "))
        match ch:
            case 1:
                log("User Selected 'Account Servicess'")
                ac_service_menu()

            case 2:
                log("User Selected 'Account Transection'")
                ac_no = int(input("\nEnter Account Number = "))
                ac_transaction_menu(ac_no)

            case 3:
                log("User Exit the Program")
                print("Program Exitted........!")
                break

            case _:
                log("Invalid Menu choice by User")
                print("Invalid Choice")


#Account Srvice Menu

def ac_service_menu():
    while True:
        ch = int(input("\n1.Create Account\n2.Get All Accounts\n3.Check Account Details\n4.Update Account\n5.Delete Account\n6.Back to Menu\nEnter Your Choice = "))
        match ch:
            case 1:
                log(f"User chose 'Create Account'")
                ac_no = int(input("Enter Account Number = "))
                check(ac_no)

            case 2:
                log("User chose 'Show All Accounts'")
                list_accounts()
                
            case 3:
                log("User chose 'Show Account Details'")
                ac_no = int(input("Enter Account Number = "))
                show_ac_details(ac_no)
                
            case 4:
                log("User chose 'Update Account'")
                ac_no = int(input("Enter Account Number to Update= "))
                update_ac(ac_no)

            case 5:
                log("User chose 'Delete Account'")
                ac_no = int(input("Enter Account Number to Delete= "))
                delete_ac(ac_no)

            case 6:
                log("User Return to Main Menu")
                print("Back to Main Menu")
                break

            case _:
                log("Invalid Menu choice by User")
                print("invalid choice...........")


#Account Transection Menu

def ac_transaction_menu(ac_no):
    log(f"User opened Transection Menu for {ac_no}")
    while True:
        ch = int(input("\n1.Check balance\n2.Widraw Money\n3.Deposite Money\n4.Back to Menu\nEnter Your Choice ="))
        match ch:
            case 1:
                log(f"User Checked Balance for {ac_no}")
                show_balance(ac_no)

            case 2:
                amount = float(input("Enter Amount You Want to Widraw = "))
                log(f"User attempted widrawal of {amount} from Account {ac_no}")
                widraw(ac_no,amount)

            case 3:
                amount = float(input("Enter Amount to Deposite = "))
                log(f"User Deposited {amount} in Account {ac_no}")
                deposite(ac_no,amount)

            case 4:
                log("User Back to Menu")
                print("Back to Main Menu")
                break

            case _:
                log("Invalid Menu choice by User")
                print("invalid choice...........")





#Updation Menu

def update_ac(ac_no):
    log(f"User in Update Menu for {ac_no}")
    while True:
        ch = int(input("\n1.Check Account befor/after update\n2.Update Name\n3.Update Account Type\n4.Reset Password\n5.Back to Menu\nEnter your choice = "))
        match ch:
            case 1:
                log(f"User check acount before/after for {ac_no}")
                show_ac_details(ac_no) 
                        
            case 2:
                log(f"User update name for {ac_no}")
                name = input("Enter New Name of Account Holder to Update = ")
                name_update(ac_no,name)

            case 3:
                log(f"User updaet account type for {ac_no}")
                ac_type = input("Enter New Account Type to Update = ")
                ac_typ_update(ac_no,ac_type)

            case 4:
                log(f"User resetting password for {ac_no}")
                password = input("Enter New Password = ")
                reset_password(ac_no,password)

            case 5:
                log(f"Back to Menu")
                print("-"*50)
                print("--Every Updation is Done--")
                print("-"*50)
                break

            case _:
                log("Invalid Menu choice by User")
                print("Invalid Choice")
                print("-"*50)

