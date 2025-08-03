import re
from datetime import datetime
from backend.db import store_alert

# Define common regex patterns
ALERT_PATTERNS = {
    "Unauthorized Access": r"unauthorized|access denied|permission denied",
    "Failed Login": r"login failed|authentication failed|invalid credentials",
    "Critical Error": r"CRITICAL|FATAL|panic",
    "System Overload": r"(cpu|memory).*(overload|limit|threshold)",
}

def check_new_alerts(logs: list[dict]) -> list[dict]:
    alerts = []
    
    for log in logs:
        for alert_type, pattern in ALERT_PATTERNS.items():
            if re.search(pattern, log['message'], re.IGNORECASE):
                alert = {
                    "timestamp": log["timestamp"],
                    "type": alert_type,
                    "message": log["message"],
                    "raw": log
                }
                store_alert(alert)
                alerts.append(alert)
                break  # avoid duplicate alert types on same log

    return alerts