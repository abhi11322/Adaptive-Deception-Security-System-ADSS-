import os
from dotenv import load_dotenv
from flask import session
from flask import Flask, render_template, request ,jsonify,redirect
import sqlite3
from datetime import datetime
import psycopg2
from detection.detect import detect_attack
from deception.engine import get_response
from config import DB_CONFIG
from ml.model import get_risk_score, train_model, predict_attack



model = train_model()

app = Flask(__name__)
load_dotenv()
app.secret_key = os.getenv(
    "FLASK_SECRET_KEY",
    "adss_default_secret"
)


# Home route
@app.route('/')
def home():
    return render_template('login.html')


@app.route('/admin')
def admin():
    return render_template('admin_login.html')



@app.route('/admin_login', methods=['POST'])
def admin_login():

    username = request.form['username']
    password = request.form['password']

    admin_user = os.getenv("ADMIN_USERNAME")
    admin_pass = os.getenv("ADMIN_PASSWORD")

    if username == admin_user and password == admin_pass:

        session['admin'] = True

        return redirect('/dashboard')

    return "Access Denied"


@app.route('/log_action', methods=['POST'])
def log_action():
    action = request.json.get('action')

    ip = request.headers.get(
        "X-Forwarded-For",
        request.remote_addr
    )

    conn = psycopg2.connect(**DB_CONFIG)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO attacker_actions (action, ip_address, time)
        VALUES (%s, %s, NOW())
    """, (action, ip))

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"status": "logged"})

# Login route (NEW)
@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    ip = request.headers.get(
    "X-Forwarded-For",
    request.remote_addr
    )

    rule_based = detect_attack(username, password)
    ml_based = predict_attack(model, username, password)
    print("RULE:", rule_based)
    print("ML:", ml_based)
    attack_type = rule_based if rule_based != "Normal" else ml_based
    
    risk_score = get_risk_score(attack_type)  
    response = get_response(attack_type)
    save_attempt(username, password, attack_type, risk_score,ip)
    if response == "db_admin_panel" :
        return render_template('db_admin.html')
    elif response == "basic_dashboard":
        return render_template('basic_dashboard.html')
    else:
        return render_template('login_failed.html')

# Function to save data


def save_attempt(username, password, attack_type, risk_score, ip):
    conn = psycopg2.connect(**DB_CONFIG)

    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO logs (username, password, time, attack_type, risk_score, ip_address)
    VALUES (%s, %s, NOW(), %s, %s, %s)
""", (username, password, attack_type, risk_score, ip))

    conn.commit()
    cursor.close()
    conn.close()

@app.route('/dashboard')
def dashboard():
    if not session.get('admin'):
        return "Unauthorized Access"

    conn = psycopg2.connect(**DB_CONFIG)

    cursor = conn.cursor()

    # Get attack counts
    cursor.execute("""
        SELECT attack_type, COUNT(*), AVG(risk_score)
        FROM logs
        GROUP BY attack_type
    """)
    attack_data = cursor.fetchall()
    cursor.execute("""
        SELECT action, COUNT(*)
        FROM attacker_actions
        GROUP BY action
    """)
    action_data = cursor.fetchall()
    cursor.execute("SELECT COUNT(*) FROM logs")
    total_attacks = cursor.fetchone()[0]

    cursor.execute("""
    SELECT COUNT(DISTINCT ip_address)
    FROM logs
    """)
    unique_ips = cursor.fetchone()[0]

    cursor.execute("""
    SELECT AVG(risk_score)
    FROM logs
    """)

    avg_risk = cursor.fetchone()[0] or 0

    if avg_risk >= 70:
        threat_level = "HIGH"
    elif avg_risk >= 40:
        threat_level = "MEDIUM"
    else:
        threat_level = "LOW"
    chart_labels = [row[0] for row in attack_data]
    chart_values = [row[1] for row in attack_data]

    cursor.close()
    conn.close()

    return render_template(
        'dashboard.html',
        attack_data=attack_data,
        action_data=action_data,
        total_attacks=total_attacks,
        unique_ips=unique_ips,
        avg_risk=avg_risk,
        threat_level=threat_level,
        chart_labels=chart_labels,
        chart_values=chart_values
    )

@app.route('/logout')
def logout():

    session.clear()
    return redirect('/admin')


if __name__ == '__main__':
    app.run(debug=True)