import re
from typing import List, Dict

# Nginx example: 127.0.0.1 - - [10/Oct/2021:13:55:36 +0000] "GET /index.html HTTP/1.1" 200 612
LOG_PATTERN = r'(?P<ip>\S+) - - \[(?P<timestamp>.*?)\] "(?P<method>\S+) (?P<url>\S+) \S+" (?P<status>\d{3}) (?P<size>\d+)'

def parse(log_text: str) -> List[Dict]:
    return [
        m.groupdict()
        for m in re.finditer(LOG_PATTERN, log_text)
    ]