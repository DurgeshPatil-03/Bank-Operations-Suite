from Bank_Employees import emp_info,new_emp,check_info,menu
from datetime import datetime as dt

#-----------------------------------------------------------------------------------------------------
#Log File function
def log(msg):
    with open( r"D:\Education\My GitHub\My Projects\Log File.txt", "at" ) as fh:
        fh.write( f"\n[{dt.now()}] {msg}" )
log("Program Started")

#-----------------------------------------------------------------------------------------------------
#Stablish Database Connection
import mysql.connector as mconnect
conn = mconnect.connect( host = "localhost",user = "root",password = "root",database = "project" )
curs = conn.cursor()


def create_ac( ac_no,ac_type,name,balance,password ):   
    curs.execute( f"INSERT INTO DATA(AC_NO,AC_TYPE,NAME,BALANCE,PASSWORD) VALUES({ ac_no },'{ ac_type }','{ name }',{ balance },'{ password }');" )
    conn.commit()

def check( ac_no ):
    curs.execute( f"SELECT * FROM DATA WHERE AC_NO = { ac_no };" )
    result = curs.fetchone()
    if result:
        log( f"{ ac_no } is Already Exists" )
        print( f"Account number { ac_no } Already exists")
    else:
        log( f"{ ac_no } is Created Succesfully" )
        ac_type = input( "Enter Account Type = " )
        name = input( "Enter Account Holders Name = " )
        balance = float( input( "Enter Amount for Opening Balance = " ) )
        password = input( "Set pasword for Account = " )
        create_ac( ac_no,ac_type,name,balance,password )
        
        

def list_accounts():
    print( "\n"+"-"*50 )
    print( "ALL ACCOUNTS DATA".center(50," ") )
    print( "-"*50 )
    curs.execute( "SELECT * FROM DATA;" )
    count = 1
    for row in curs:
        print( f"Customer No          : { count }" )
        print( f"Account Number       : { row[0] }" )
        print( f"Account Type         : { row[1] }" )
        print( f"Account Holders Name : { row[2] }" )
        print( f"Available Balance    : { row[3] }" )
        print( f"Account Password     : { row[4] }" )
        print( "-"*50 )
        count += 1

def show_ac_details( ac_no ):
    print( "\n"+"-"*50 )    
    curs.execute( f"SELECT * FROM DATA WHERE AC_NO = { ac_no };" )
    for row in curs:
        print( f"Account Number       : { row[0] }" )
        print( f"Account Type         : { row[1] }" )
        print( f"Account Holders Name : { row[2] }" )
        print( f"Available Balance    : { row[3] }" )
        print( f"Account Password     : { row[4] }" )
        print( "-"*50 )
        break
    else:
        print( "Entered Account number not Exist or Wrong Account No." )
        print( "-"*50 )

#-------------------------------------------------------------------------------------------------------------------------------------
#Account Updation Section

def name_update( ac_no,name ):
    curs.execute( f"UPDATE DATA SET NAME = '{ name }' WHERE AC_NO = { ac_no };" )
    print( "-"*50 )
    print( "--Name Updated Successfully--" )
    print( "-"*50 )
    conn.commit()

def ac_typ_update( ac_no,ac_type ):
    curs.execute( f"UPDATE DATA SET AC_TYPE = '{ ac_type }' WHERE AC_NO = { ac_no };" )
    print( "-"*50 )
    print( "--Account Type Updated Succesfully--" )
    print( "-"*50 )
    conn.commit()

def reset_password( ac_no,password ):
    curs.execute( f"UPDATE DATA SET PASSWORD = '{ password }' WHERE AC_NO = { ac_no };" )
    print( "-"*50 )
    print( "--Password Reseted Succesfully--" )
    print( "-"*50 )
    conn.commit()


def update_ac( ac_no ):
    log( f"User in Update Menu for { ac_no }" )
    while True:
        ch = int( input( "\n1.Check Account befor/after update\n2.Update Name\n3.Update Account Type\n4.Reset Password\n5.Back to Menu\nEnter your choice = " ) )
        match ch:
            case 1:
                log( f"User check acount before/after for { ac_no }" )
                show_ac_details( ac_no ) 
                        
            case 2:
                log( f"User update name for { ac_no }" )
                name = input( "Enter New Name of Account Holder to Update = " )
                name_update( ac_no,name )

            case 3:
                log( f"User updaet account type for { ac_no }" )
                ac_type = input( "Enter New Account Type to Update = " )
                ac_typ_update( ac_no,ac_type )

            case 4:
                log( f"User resetting password for { ac_no }" )
                password = input( "Enter New Password = " )
                reset_password( ac_no,password )

            case 5:
                log( f"User back to menu" )
                print( "--Every Updation is Done--" )
                print( "-"*50 )
                break

            case _:
                log( "Invalid Menu choice by User" )
                print( "Invalid Choice" )
                print( "-"*50 )

            
#-------------------------------------------------------------------------------------------------------------------------------------
#Account Servicess Section

def ac_service_menu():
    while True:
        ch = int( input( "\n1.Create Account\n2.Get All Accounts\n3.Check Account Details\n4.Update Account\n5.Back to Menu\nEnter Your Choice = " ) )
        match ch:
            case 1:
                log( f"User chose 'Create Account'" )
                ac_no = int( input( "Enter Account Number = " ) )
                check( ac_no )

            case 2:
                log( "User chose 'Show All Accounts'" )
                list_accounts()
                
            case 3:
                log( "User chose 'Show Account Details'" )
                ac_no = int( input( "Enter Account Number = " ) )
                show_ac_details( ac_no )
                
            case 4:
                log( "User chose 'Update Account'" )
                ac_no = int( input( "Enter Account Number to Update= " ) )
                update_ac( ac_no )

            case 5:
                log( "User Return to Main Menu" )
                print( "Exitting......" )
                break

            case _:
                log( "Invalid Menu choice by User" )
                print( "invalid choice..........." )

#-------------------------------------------------------------------------------------------------------------------------------------
#Account Transection Section

def show_balance( ac_no ):
    curs.execute( f"SELECT BALANCE FROM DATA WHERE AC_NO = { ac_no };" )
    for row in curs:
        print( "-"*50 )
        print( f"Available Balance in your Account is { row[0] }" )
        print( "-"*50 )

def deposite( ac_no,amount ):    
    curs.execute( f"UPDATE DATA SET BALANCE = (BALANCE + { amount }) WHERE AC_NO = { ac_no };" )
    print( "-"*50 )
    print( f"{ amount } Rupees Deposited In Your Account Succesfully" )
    print( "-"*50 )
    conn.commit()
    
def widraw( ac_no,amount ):
    curs.execute( f"UPDATE DATA SET BALANCE = (BALANCE - { amount }) WHERE AC_NO = { ac_no };" )
    print( "-"*50 )
    print( f"{ amount } Rupees Widrawen from Your Account Succesfully" )
    print( "-"*50 )
    conn.commit()

def ac_transaction_menu( ac_no ):
    log( f"User opened Transection Menu for { ac_no }" )
    while True:
        ch = int( input("\n1.Check balance\n2.Widraw Money\n3.Deposite Money\n4.Back to Menu\nEnter Your Choice =" ) )
        match ch:
            case 1:
                log( f"User Checked Balance for { ac_no }" )
                show_balance( ac_no )

            case 2:
                amount = float( input( "Enter Amount You Want to Widraw = " ) )
                log( f"User attempted widrawal of { amount } from Account { ac_no }" )
                widraw( ac_no,amount )

            case 3:
                amount = float( input( "Enter Amount to Deposite = " ) )
                log( f"User Deposited { amount } in Account { ac_no }" )
                deposite( ac_no,amount )

            case 4:
                log( "User Back to Menu" )
                print( "Exitting......" )
                break

            case _:
                log( "Invalid Menu choice by User" )
                print( "invalid choice..........." )
#-----------------------------------------------------------------------------------------------------------------------
#Main Menu Section

def main_menu():
    log( "User opened Main Menu" )
    while True:
        ch = int( input( "\n1.Account Servicess\n2.Account transaction\n3.Exit Programs\nEnter Your Choice = " ) )
        match ch:
            case 1:
                log( "User Selected 'Account Servicess'" )
                ac_service_menu()

            case 2:
                log( "User Selected 'Account Transection'" )
                ac_no = int(input( "\nEnter Account Number = " ) )
                ac_transaction_menu( ac_no )

            case 3:
                log( "User Exit the Program" )
                print( "Program Exitted........!" )
                break

            case _:
                log( "Invalid Menu choice by User" )
                print( "Invalid Choice" )

#-----------------------------------------------------------------------------------------------------------------------
#Employee Login Section

def emp_login():
    while True:
        print( "-"*50 )
        print( "EMPLOYEE LOGIN".center( 50," " ) )
        print( "-"*50 )
        user_name = input( "Enter Employee User Name = " )
        password = input( "Enter Password = " )

        log( f"Emp_Log-In Attempted | User = { user_name }" )

        result = check_info( user_name,password )
        if result:
            log( f"Emp_Log-In Succesfull | User = { user_name }" )
            main_menu()
        else:
            log( f"Emp_Log-In Failed | User = { user_name }" )

emp_login()
curs.close()
conn.close()
