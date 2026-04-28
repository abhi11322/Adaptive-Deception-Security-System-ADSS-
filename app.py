from flask import Flask, render_template, request ,jsonify
import sqlite3
from datetime import datetime
import psycopg2
from detection.detect import detect_attack
from deception.engine import get_response

app = Flask(__name__)

# Home route
@app.route('/')
def home():
    return render_template('login.html')



@app.route('/log_action', methods=['POST'])
def log_action():
    action = request.json.get('action')

    conn = psycopg2.connect(
        host="localhost",
        database="adss_db",
        user="postgres",
        password="Abhiboss@333"
    )

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO attacker_actions (action, time)
        VALUES (%s, NOW())
    """, (action,))

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"status": "logged"})

# Login route (NEW)
@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    # Save attempt
    attack_type = detect_attack(username, password)

    save_attempt(username, password, attack_type)
    response = get_response(attack_type)

    if response == "fake_dashboard":
        return render_template('fake_dashboard.html')
    else:
        return render_template('login_failed.html')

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