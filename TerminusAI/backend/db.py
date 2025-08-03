import json
import os

ALERT_DB = "data/alerts.json"

def store_alert(alert: dict):
    alerts = get_all_alerts()
    alerts.append(alert)
    
    with open(ALERT_DB, "w") as f:
        json.dump(alerts, f, indent=2)

def get_all_alerts() -> list[dict]:
    if not os.path.exists(ALERT_DB):
        return []
    with open(ALERT_DB) as f:
        return json.load(f)

def mark_alert_issued(index: int):
    alerts = get_all_alerts()
    if 0 <= index < len(alerts):
        alerts[index]["issued"] = True
    with open(ALERT_DB, "w") as f:
        json.dump(alerts, f, indent=2)