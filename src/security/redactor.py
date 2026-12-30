"""Context redactor for zero-trust (v263)."""

import re
from typing import Any, Dict

class ContextRedactor:
    def redact(self, data: Any) -> Any:
        if isinstance(data, dict):
            return {k: self.redact(v) for k, v in data.items() if not self._is_sensitive_key(k)}
        if isinstance(data, str):
            return self._redact_string(data)
        return data

    def _is_sensitive_key(self, key: str) -> bool:
        sensitive = ["key", "secret", "token", "password", "private", "seed", "mnemonic"]
        return any(s in key.lower() for s in sensitive)

    def _redact_string(self, text: str) -> str:
        patterns = [
            r'sk-[a-zA-Z0-9]{20,}',
            r'ghp_[a-zA-Z0-9]{36}',
            r'github_pat_[a-zA-Z0-9_]{20,}',
            r'xoxb-[a-zA-Z0-9-]{20,}',  # Slack bot token
            r'AKIA[0-9A-Z]{16}',
            r'eyJ[A-Za-z0-9-_]+\.[A-Za-z0-9-_]+\.[A-Za-z0-9-_]+',
            r'0x[a-fA-F0-9]{40}',
            r'bc1[a-zA-Z0-9]{25,39}',
            r'[1-9A-HJ-NP-Za-km-z]{32,44}',
        ]
        for pat in patterns:
            text = re.sub(pat, '***REDACTED***', text)
        return text
