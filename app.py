from auth import emp_login
from db import conn

if __name__ == "__main__":
    try:
        emp_login()
    # except:
    #     print("Somthing Error")
    finally:
        conn.close()
        