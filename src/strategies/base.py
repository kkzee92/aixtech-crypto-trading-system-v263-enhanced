"""Base strategy interface (v263)."""

from typing import Any, Dict

class BaseStrategy:
    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        raise NotImplementedError
