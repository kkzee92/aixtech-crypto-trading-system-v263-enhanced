"""HMAC-chained audit logger (v263)."""

import hashlib
import hmac
import json
from datetime import datetime
from typing import Any, Dict

class AuditLogger:
    def __init__(self, key: str = "demo_audit_key_v263"):
        self.key = key.encode()
        self.chain = []

    def log_event(self, event_type: str, data: Dict[str, Any]) -> Dict[str, Any]:
        entry = {
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "event": event_type,
            "data": data,
            "prev_hash": self.chain[-1]["hash"] if self.chain else "genesis"
        }
        payload = json.dumps(entry, sort_keys=True)
        digest = hmac.new(self.key, payload.encode(), hashlib.sha256).hexdigest()
        entry["hash"] = digest
        self.chain.append(entry)
        return entry
