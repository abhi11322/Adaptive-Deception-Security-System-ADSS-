from flask import Flask, render_template, request
import sqlite3
from datetime import datetime
import psycopg2
from detection.detect import detect_attack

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
    attack_type = detect_attack(username, password)

    save_attempt(username, password, attack_type)

    return f"Detected: {attack_type}"

# Function to save data


def save_attempt(username, password, attack_type):
    conn = psycopg2.connect(
        host="localhost",
        database="adss_db",
        user="postgres",
        password="Abhiboss@333"
    )

    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO logs (username, password, time, attack_type)
    VALUES (%s, %s, NOW(), %s)
    """, (username, password, attack_type))

    conn.commit()
    cursor.close()
    conn.close()

if __name__ == '__main__':
    app.run(debug=True)