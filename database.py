import mysql.connector

class Database:
    def connect(self):
        connection = mysql.connector.connect(
            host="YOUR_HOST",
            port=YOUR_PORT,
            user="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            database="YOUR_DATABASE"
        )
        return connection

db = Database()
connection = db.connect()