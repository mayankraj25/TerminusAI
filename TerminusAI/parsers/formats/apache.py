import re
from typing import List, Dict

# Example: 127.0.0.1 - frank [10/Oct/2021:13:55:36 -0700] "GET /apache_pb.gif HTTP/1.0" 200 2326
LOG_PATTERN = r'(?P<ip>\S+) \S+ \S+ \[(?P<timestamp>.*?)\] "(?P<method>\S+) (?P<url>\S+) \S+" (?P<status>\d{3}) (?P<size>\d+)'

def parse(log_text: str) -> List[Dict]:
    return [
        m.groupdict()
        for m in re.finditer(LOG_PATTERN, log_text)
    ]