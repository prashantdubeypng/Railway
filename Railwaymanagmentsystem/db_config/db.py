import mysql.connector
from mysql.connector import Error
"""
@author prashantdubeypng 
we are using the mysql for testing the application in the localhost
we are connecting the whole application to the database
and tru to remove the load to the database
Last_Upadted: 23/03/2026"""
class Database:
    def __init__(self):
        self.connection = None
    def connect(self):
        try:
          self.connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password='Prashant@1234',
            database='Railway'
        )

          if self.connection.is_connected():
            print("Connected to MySQL database")
            return self.connection
        except Error as e:
          print(f"Error: {e}")
    def close(self):
       self.connection.close()
database = Database()