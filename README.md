# ADSS (Attack Detection and Security System)

ADSS is a Flask-based web application for hybrid threat detection, deception, and security telemetry. It combines rule-based attack detection with a machine learning classifier, logs suspicious behavior to PostgreSQL, and includes an admin dashboard for threat analytics.

## Features

- Login monitoring with rule-based detection for SQL injection and suspicious input patterns
- ML-based attack prediction using a trained Random Forest model
- Risk scoring for detected events
- Deception engine that redirects detected attackers to fake admin or basic dashboards
- PostgreSQL logging for login attempts and attacker actions
- Admin authentication and a dashboard showing attack trends, action counts, and threat levels
- Flask templates for login, admin landing pages, and dashboards

## Project Structure

- `app.py` — Flask application routes and core request handling
- `config.py` — PostgreSQL database configuration using environment variables
- `detection/detect.py` — rule-based attack detection logic
- `deception/engine.py` — response selection based on attack type
- `ml/model.py` — training and prediction using a Random Forest classifier
- `ml/training_data.csv` — sample training dataset for the model
- `templates/` — HTML templates for login, dashboards, and admin pages
- `static/style.css` — user interface styling

## Prerequisites

- Python 3.10+ (or a supported Python 3 version)
- PostgreSQL database
- `pip` package manager

## Setup

1. Clone or copy the project into your workspace.
2. Create and activate a Python virtual environment.

```bash
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies.

```bash
pip install flask python-dotenv psycopg2-binary pandas scikit-learn
```

4. Create a `.env` file in `adss/` with the following values:

```ini
FLASK_SECRET_KEY=your_secret_key
ADMIN_USERNAME=admin
ADMIN_PASSWORD=admin_password
DB_HOST=localhost
DB_NAME=your_database
DB_USER=your_db_user
DB_PASSWORD=your_db_password
DB_PORT=5432
```

5. Configure PostgreSQL schema.

Create database tables used by the app:

```sql
CREATE TABLE logs (
    id SERIAL PRIMARY KEY,
    username TEXT,
    password TEXT,
    time TIMESTAMP DEFAULT NOW(),
    attack_type TEXT,
    risk_score INTEGER,
    ip_address TEXT
);

CREATE TABLE attacker_actions (
    id SERIAL PRIMARY KEY,
    action TEXT,
    ip_address TEXT,
    time TIMESTAMP DEFAULT NOW()
);
```

6. Update the `ml/training_data.csv` dataset if you want to retrain the model or improve detection accuracy.

## Running the App

From the `adss/` folder:

```bash
python app.py
```

Then open `http://127.0.0.1:5000/` in your browser.

## Admin Access

Visit `http://127.0.0.1:5000/admin` and sign in with the credentials defined in `.env`. The admin dashboard displays:

- Attack types and counts
- Attacker action summaries
- Total attack volume
- Unique IP addresses
- Average risk score and threat level

## Notes

- The app currently uses a hardcoded path to `ml/training_data.csv` in `ml/model.py`. Update it if the project path changes.
- `app.py` saves login attempts and attacker actions to PostgreSQL, so ensure your DB credentials and connection are correct.
- This is intended for demonstration and research purposes; do not use it as a production security solution without additional hardening.

## License

This project has no license file included. Add one if you want to publish or share the repository publicly.
