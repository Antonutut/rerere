import psycopg2
import os
from flask import Flask

app = Flask(__name__)

DB_HOST = os.getenv("DB_HOST", "db")
DB_NAME = os.getenv("DB_NAME", "testdb")
DB_USER = os.getenv("DB_USER", "admin")
DB_PASSWORD = os.getenv("DB_PASSWORD", "admin")

def db_connect():
    try:
        conn = psycopg2.connect(
            host=DB_HOST,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD
        )
        return conn
    except Exception as e:
        return None

@app.route("/")
def hello():
    conn = db_connect()
    if conn:
        return "Connected to DB container!"
    else:
        return "DB connection failed"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
