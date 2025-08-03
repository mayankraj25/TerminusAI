import re
from typing import List,Dict

LOG_PATTERN = r"(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2},\d{3}) - (?P<level>\w+) - (?P<message>.*)"

def parse(log_text:str) -> List[Dict]:
    matches=re.finditer(LOG_PATTERN,log_text)
    parsed_logs = []
    for m in matches:
        log_entry={
            "timestamp": m.group("timestamp"),
            "level": m.group("level"),
            "message": m.group("message")
        }
        parsed_logs.append(log_entry)
    return parsed_logs