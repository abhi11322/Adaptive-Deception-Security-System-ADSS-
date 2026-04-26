from flask import Flask, render_template, request
import sqlite3
from datetime import datetime
import psycopg2

app = Flask(__name__)

# Home route
@app.route('/')
def home():
    return render_template('login.html')

# Login route (NEW)
@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    # Save attempt
    save_attempt(username, password)

    return "Login attempt recorded"

# Function to save data


def save_attempt(username, password):
    conn = psycopg2.connect(
        host="localhost",
        database="adss_db",
        user="postgres",
        password="Abhiboss@333"
    )

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO logs (username, password, time)
        VALUES (%s, %s, NOW())
    """, (username, password))

    conn.commit()
    cursor.close()
    conn.close()

if __name__ == '__main__':
    app.run(debug=True)