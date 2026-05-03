"""PCBWay API client — PCB quoting, ordering, and Gerber upload.

Ranked #2 in the Forkable Factory API probe (score 65/100) — parameter-based quoting
is the PCB-vendor equivalent of CAD-from-file.
See: https://romanmartins.com/manufacturing-apis

Docs: https://api-partner.pcbway.com/
Auth: API key + partner account. Register at partner.pcbway.com.

Required env vars:
    PCBWAY_API_KEY
    PCBWAY_API_SECRET   (if using HMAC signing — some endpoints require it)

Typical flow:
    client = PCBWayClient.from_env()
    quote = client.quote(board_spec)
    order = client.place_order(gerber_path, quote_id, ...)
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Any

import requests

API_BASE = "https://api-partner.pcbway.com"


@dataclass
class PCBWayClient:
    api_key: str
    api_secret: str | None = None

    @classmethod
    def from_env(cls) -> "PCBWayClient":
        key = os.environ.get("PCBWAY_API_KEY")
        if not key:
            raise RuntimeError(
                "Set PCBWAY_API_KEY env var. Register at https://partner.pcbway.com/. "
                "Some endpoints also require PCBWAY_API_SECRET (HMAC signing)."
            )
        return cls(api_key=key, api_secret=os.environ.get("PCBWAY_API_SECRET"))

    def _headers(self) -> dict[str, str]:
        return {"ApiKey": self.api_key, "Content-Type": "application/json"}

    # ────────────────────────────────────────────────────────────
    # Quoting — parameter-based (synchronous)
    # ────────────────────────────────────────────────────────────
    def quote(self, board_spec: dict[str, Any]) -> dict[str, Any]:
        """Get a PCB quote from parameters.

        board_spec keys (common):
            layer_count: int
            dimension_x_mm: float
            dimension_y_mm: float
            quantity: int
            thickness_mm: float     (e.g. 1.6)
            surface_finish: str     (e.g. 'HASL', 'ENIG')
            material: str           (e.g. 'FR4')
            min_track_spacing_mm: float

        Returns a dict with priceList[] — objects containing BuildDays, BuildText,
        Express, Standard, Price. Plus Shipping struct.
        """
        r = requests.post(
            f"{API_BASE}/api/Pcb/PcbQuotation",
            headers=self._headers(),
            json=board_spec,
            timeout=30,
        )
        r.raise_for_status()
        return r.json()

    # ────────────────────────────────────────────────────────────
    # Ordering — 4-step flow
    # ────────────────────────────────────────────────────────────
    def place_order(
        self,
        gerber_path_or_url: str,
        board_spec: dict[str, Any],
        shipping: dict[str, Any],
        pay_mode: str = "partner",
    ) -> dict[str, Any]:
        """Place a PCB order. Five-step documented flow simplified:
        (1) Quote → (2) PlaceOrder with Gerber → (3) GetFreight → (4) ConfirmOrder.

        pay_mode:
            'partner' — Pay from partner account balance (fully automated).
            'pcbway'  — Returns PCBWayPayUrl for web redirect (breaks end-to-end).
        """
        # (1) Quote
        quote = self.quote(board_spec)

        # (2) Upload Gerber + place tentative order
        with open(gerber_path_or_url, "rb") as f:
            import base64
            gerber_b64 = base64.b64encode(f.read()).decode()
        place_payload = {
            **board_spec,
            "GerberFile": gerber_b64,
            "FileName": os.path.basename(gerber_path_or_url),
            "PayMode": pay_mode,
        }
        r = requests.post(
            f"{API_BASE}/api/Pcb/PlaceOrder",
            headers=self._headers(),
            json=place_payload,
            timeout=120,
        )
        r.raise_for_status()
        order = r.json()
        order_id = order.get("OrderID") or order.get("orderId")

        # (3) Get freight
        freight = requests.post(
            f"{API_BASE}/api/Pcb/GetFreightByOrder",
            headers=self._headers(),
            json={"OrderID": order_id, **shipping},
            timeout=30,
        )
        freight.raise_for_status()

        # (4) Confirm
        confirm = requests.post(
            f"{API_BASE}/api/Pcb/ConfirmOrder",
            headers=self._headers(),
            json={"OrderID": order_id},
            timeout=30,
        )
        confirm.raise_for_status()

        return {
            "order_id": order_id,
            "quote": quote,
            "order": order,
            "freight": freight.json(),
            "confirmation": confirm.json(),
        }

    def get_order_status(self, order_id: str) -> dict[str, Any]:
        r = requests.get(
            f"{API_BASE}/api/Pcb/GetOrderStatus",
            headers=self._headers(),
            params={"OrderID": order_id},
            timeout=30,
        )
        r.raise_for_status()
        return r.json()


if __name__ == "__main__":
    # Smoke test.
    client = PCBWayClient.from_env()
    # Minimal 2-layer 50x50 board quote
    spec = {
        "layer_count": 2,
        "dimension_x_mm": 50,
        "dimension_y_mm": 50,
        "quantity": 10,
        "thickness_mm": 1.6,
        "surface_finish": "HASL",
        "material": "FR4",
    }
    print("Sample quote:", client.quote(spec))
