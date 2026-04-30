def get_response(attack_type):
    if attack_type == "SQL Injection":
        return "db_admin_panel"

    elif attack_type == "Weak Attempt":
        return "basic_dashboard"

    elif attack_type == "Normal":
        return "login_failed"

    else:
        return "login_failed"