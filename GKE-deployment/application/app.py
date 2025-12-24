from flask import Flask
import mysql.connector
import os

app = Flask(__name__)

DB_HOST = os.getenv("DB_HOST", "mysql-service")
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_NAME = os.getenv("DB_NAME", "flaskdb")

def init_db():
    try:
        mydb = mysql.connector.connect(
            host=DB_HOST, user=DB_USER, password=DB_PASSWORD
        )
        cursor = mydb.cursor()
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
        mydb.database = DB_NAME
        cursor.execute(
            "CREATE TABLE IF NOT EXISTS users (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255))"
        )
        mydb.commit()
        cursor.close()
        mydb.close()
        print("Database initialized successfully!")
    except Exception as e:
        print(f"Database initialization error: {e}")

@app.route('/')
def hello_world():
    return 'Hello, My name is Anshika Varshney..'

@app.route('/users')
def get_users():
    try:
        mydb = mysql.connector.connect(
            host=DB_HOST, user=DB_USER, password=DB_PASSWORD, database=DB_NAME
        )
        cursor = mydb.cursor()
        cursor.execute("SELECT * FROM users")
        users = cursor.fetchall()
        cursor.close()
        mydb.close()
        return str(users)
    except Exception as e:
        return f"Error: {e}"

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000)
