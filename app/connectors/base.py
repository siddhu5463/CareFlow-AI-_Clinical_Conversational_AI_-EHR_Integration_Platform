"""Reusable REST connector with auth and retry, used by MCP servers for CRM/order APIs."""
import time
import urllib.request
import json


class BaseConnector:
    def __init__(self, base_url: str, token: str = "", retries: int = 3):
        self.base_url, self.token, self.retries = base_url.rstrip("/"), token, retries

    def get(self, path: str) -> dict:
        req = urllib.request.Request(f"{self.base_url}/{path.lstrip('/')}",
                                     headers={"Authorization": f"Bearer {self.token}"})
        for attempt in range(self.retries):
            try:
                with urllib.request.urlopen(req, timeout=10) as r:
                    return json.load(r)
            except Exception:
                time.sleep(2 ** attempt)
        raise RuntimeError(f"GET {path} failed after {self.retries} retries")
