"""JLCPCB API client — PCB, PCB assembly, 3D printing, component search.

JLCPCB has the most comprehensive manufacturing API stack in the probe: four
public APIs (PCB, Stencil, 3D Printing, Components). See:
https://romanmartins.com/manufacturing-apis

Docs: https://jlcpcb.com/api (production), https://jlc3dp.com/api (3D printing)
Auth: App key + customer code. Register at jlcpcb.com and request API access.

Required env vars:
    JLCPCB_APP_KEY
    JLCPCB_APP_SECRET
    JLCPCB_CUSTOMER_CODE

Typical flow:
    client = JLCPCBClient.from_env()
    pcb_quote = client.quote_pcb(spec)
    parts = client.search_components(keyword="ESP32-C3")
    print_quote = client.quote_3dp("model.stl", material="PLA")
"""

from __future__ import annotations

import os
import time
import hashlib
from dataclasses import dataclass
from typing import Any

import requests

API_BASE_PCB = "https://jlcpcb.com/api"
API_BASE_3DP = "https://jlc3dp.com/api"
API_BASE_PARTS = "https://jlcpcb.com/api/parts"


@dataclass
class JLCPCBClient:
    app_key: str
    app_secret: str
    customer_code: str

    @classmethod
    def from_env(cls) -> "JLCPCBClient":
        key = os.environ.get("JLCPCB_APP_KEY")
        secret = os.environ.get("JLCPCB_APP_SECRET")
        code = os.environ.get("JLCPCB_CUSTOMER_CODE")
        if not (key and secret and code):
            raise RuntimeError(
                "Set JLCPCB_APP_KEY, JLCPCB_APP_SECRET, JLCPCB_CUSTOMER_CODE env vars. "
                "Request API access at https://jlcpcb.com/api."
            )
        return cls(app_key=key, app_secret=secret, customer_code=code)

    # ────────────────────────────────────────────────────────────
    # Signed request helper (HMAC-style)
    # ────────────────────────────────────────────────────────────
    def _sign(self, timestamp: str, body: str = "") -> str:
        raw = f"{self.app_key}{timestamp}{body}{self.app_secret}"
        return hashlib.md5(raw.encode()).hexdigest().upper()

    def _headers(self, body: str = "") -> dict[str, str]:
        ts = str(int(time.time() * 1000))
        return {
            "appKey": self.app_key,
            "timestamp": ts,
            "sign": self._sign(ts, body),
            "customerCode": self.customer_code,
            "Content-Type": "application/json",
        }

    # ────────────────────────────────────────────────────────────
    # PCB quote
    # ────────────────────────────────────────────────────────────
    def quote_pcb(self, spec: dict[str, Any]) -> dict[str, Any]:
        """Get a PCB quote from parameters (layers, size, qty, finish, etc.)."""
        import json
        body = json.dumps(spec)
        r = requests.post(
            f"{API_BASE_PCB}/pcb/quote",
            headers=self._headers(body),
            data=body,
            timeout=30,
        )
        r.raise_for_status()
        return r.json()

    # ────────────────────────────────────────────────────────────
    # 3D printing quote
    # ────────────────────────────────────────────────────────────
    def quote_3dp(self, file_path: str, material: str = "PLA", quantity: int = 1) -> dict[str, Any]:
        """Upload a 3D model and get a print quote."""
        with open(file_path, "rb") as f:
            files = {"file": (os.path.basename(file_path), f)}
            data = {"material": material, "quantity": str(quantity)}
            headers = {
                k: v for k, v in self._headers().items() if k != "Content-Type"
            }
            r = requests.post(
                f"{API_BASE_3DP}/quote",
                headers=headers,
                files=files,
                data=data,
                timeout=120,
            )
        r.raise_for_status()
        return r.json()

    # ────────────────────────────────────────────────────────────
    # Component search (LCSC catalog)
    # ────────────────────────────────────────────────────────────
    def search_components(self, keyword: str, limit: int = 20) -> list[dict[str, Any]]:
        """Search LCSC's component catalog by keyword (MPN, description, etc.)."""
        r = requests.get(
            f"{API_BASE_PARTS}/search",
            headers=self._headers(),
            params={"keyword": keyword, "limit": limit},
            timeout=30,
        )
        r.raise_for_status()
        return r.json().get("data", [])


if __name__ == "__main__":
    # Smoke test — auth + minimal search.
    client = JLCPCBClient.from_env()
    print(client.search_components("ESP32-C3", limit=3))
