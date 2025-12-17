import json
import uuid
from datetime import datetime

def log_request(data: dict):
    data["ts"] = datetime.utcnow().isoformat() + "Z"
    print(json.dumps(data))
