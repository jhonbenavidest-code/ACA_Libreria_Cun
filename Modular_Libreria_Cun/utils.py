# utils.py
import json
from dataclasses import asdict

def print_product(p):
    print(json.dumps(asdict(p), ensure_ascii=False, indent=2))
