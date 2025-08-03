import json
from typing import List, Dict

def parse(log_text: str) -> List[Dict]:
    lines = log_text.strip().split("\n")
    return [json.loads(line) for line in lines if line.strip()]