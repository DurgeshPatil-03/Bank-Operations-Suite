import mysql.connector as mconnect

conn = mconnect.connect(
    host = "localhost",
    user = "root",
    password = "root",
    database = "project"
)
