def get_response(attack_type):
    if attack_type == "SQL Injection":
        return "fake_dashboard"
    elif attack_type == "Weak Attempt":
        return "fake_dashboard"
    else:
        return "login_failed"