import re

def detect_attack(username, password):
    input_data = (username + " " + password).lower()
    print("INPUT:", input_data)
    sql_patterns = [
        r"\b(or|and)\b\s+\d+\s*=\s*\d+",              # OR 1=1
        r"\b(or|and)\b\s+['\"]?.+['\"]?\s*=\s*['\"]?.+['\"]?",  # OR 'a'='a
        r"--",                                        # SQL comments
        r";",                                         # statement chaining
        r"\bunion\s+select\b",
        r"\b(drop|delete|insert|update)\b",
        r"\b(select\s+\*)\b",
        r"\binformation_schema\b",
        r"\bsleep\s*\(",
        r"\bbenchmark\s*\("
    ]

    for pattern in sql_patterns:
        print("Testing pattern:", pattern)
        if re.search(pattern, input_data, re.IGNORECASE):
            print("MATCHED:", pattern)
            return "SQL Injection"

    if len(password) < 4:
        return "Weak Attempt"
    
    if re.search(r"['\"]\s*\b(or|and)\b", input_data, re.IGNORECASE):
        return "Suspicious Input"

    if "'" in password:
        return "Suspicious Input"

    if ";" in password:
        return "Suspicious Input"

    return "Normal"

    