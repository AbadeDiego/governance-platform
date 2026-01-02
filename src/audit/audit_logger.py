import json
from datetime import datetime

def log_event(event_type, payload):
    log = {
        "timestamp": datetime.utcnow().isoformat(),
        "event": event_type,
        "payload": payload
    }
    with open("audit_log.json", "a") as f:
        f.write(json.dumps(log) + "\n")
