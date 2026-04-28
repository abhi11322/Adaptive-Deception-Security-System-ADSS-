import re

def detect_attack(username, password):
    input_data = username + " " + password

    # SQL Injection patterns
    sql_patterns = [
        r"(\bor\b|\band\b).*=.*",     
        r"(['\";])",                 
        r"(union.*select)",           
        r"(drop|delete|insert|update)", 
    ]

    for pattern in sql_patterns:
        if re.search(pattern, input_data, re.IGNORECASE):
            return "SQL Injection"

    # Very basic brute force detection (placeholder)
    if len(password) < 4:
        return "Weak Attempt"

    return "Normal"