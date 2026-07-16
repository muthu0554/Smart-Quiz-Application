import mysql.connector


def get_connection():
 return mysql.connector.connect(
host="localhost",
user="root",
password="Muthu@005",
database="quiz_db"
)
