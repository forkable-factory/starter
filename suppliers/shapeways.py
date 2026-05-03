"""Shapeways API client — 3D printing quotes and orders.

Ranked #1 in the Forkable Factory API probe (score 88/100) for agent-readiness.
See: https://romanmartins.com/manufacturing-apis

Docs: https://developers.shapeways.com/
Auth: OAuth 2.0 (client_credentials flow for own account; authorization_code for multi-user)

Required env vars:
    SHAPEWAYS_CLIENT_ID
    SHAPEWAYS_CLIENT_SECRET

Typical flow:
    client = ShapewaysClient.from_env()
    model_id = client.upload_model("path/to/part.stl")
    price = client.get_price(model_id)
    order_id = client.place_order(model_id, material_id="steel", shipping_address={...})
"""

from __future__ import annotations

import os
import time
from base64 import b64encode
from dataclasses import dataclass
from typing import Any

import requests

API_BASE = "https://api.shapeways.com"
OAUTH_URL = f"{API_BASE}/oauth2/token"


@dataclass
class ShapewaysClient:
    client_id: str
    client_secret: str
    _access_token: str | None = None
    _token_expires_at: float = 0.0

    @classmethod
    def from_env(cls) -> "ShapewaysClient":
        cid = os.environ.get("SHAPEWAYS_CLIENT_ID")
        cs = os.environ.get("SHAPEWAYS_CLIENT_SECRET")
        if not cid or not cs:
            raise RuntimeError(
                "Set SHAPEWAYS_CLIENT_ID and SHAPEWAYS_CLIENT_SECRET env vars. "
                "Sign up at https://developers.shapeways.com/ — self-serve, no approval gate."
            )
        return cls(client_id=cid, client_secret=cs)

    # ────────────────────────────────────────────────────────────
    # Auth
    # ────────────────────────────────────────────────────────────
    def _get_token(self) -> str:
        if self._access_token and time.time() < self._token_expires_at - 60:
            return self._access_token
        basic = b64encode(f"{self.client_id}:{self.client_secret}".encode()).decode()
        r = requests.post(
            OAUTH_URL,
            headers={"Authorization": f"Basic {basic}"},
            data={"grant_type": "client_credentials"},
            timeout=30,
        )
        r.raise_for_status()
        data = r.json()
        self._access_token = data["access_token"]
        self._token_expires_at = time.time() + int(data.get("expires_in", 3600))
        return self._access_token

    def _headers(self) -> dict[str, str]:
        return {"Authorization": f"Bearer {self._get_token()}"}

    # ────────────────────────────────────────────────────────────
    # Model upload + pricing
    # ────────────────────────────────────────────────────────────
    def upload_model(self, path: str, title: str | None = None) -> str:
        """Upload a 3D model file. Returns modelId (str).

        Pricing is async — call get_price(model_id) after upload completes.
        """
        with open(path, "rb") as f:
            encoded = b64encode(f.read()).decode()
        payload = {
            "file": encoded,
            "fileName": os.path.basename(path),
            "hasRightsToModel": 1,
            "acceptTermsAndConditions": 1,
            "title": title or os.path.basename(path),
        }
        r = requests.post(
            f"{API_BASE}/models/v1",
            headers={**self._headers(), "Content-Type": "application/json"},
            json=payload,
            timeout=60,
        )
        r.raise_for_status()
        return str(r.json()["modelId"])

    def get_price(self, model_id: str) -> dict[str, Any]:
        """Fetch model detail including materials[].price, printable flag, rejections."""
        r = requests.get(
            f"{API_BASE}/models/{model_id}/v1",
            headers=self._headers(),
            timeout=30,
        )
        r.raise_for_status()
        return r.json()

    # ────────────────────────────────────────────────────────────
    # Ordering
    # ────────────────────────────────────────────────────────────
    def place_order(
        self,
        model_id: str,
        material_id: str,
        quantity: int,
        shipping_address: dict[str, Any],
        payment_method: str = "credit_card",
    ) -> dict[str, Any]:
        """Place a full order (including payment). Returns orderId + productionOrderIds."""
        payload = {
            "items": [
                {"modelId": model_id, "materialId": material_id, "quantity": quantity}
            ],
            "shippingAddress": shipping_address,
            "paymentMethod": payment_method,
        }
        r = requests.post(
            f"{API_BASE}/orders/v1",
            headers={**self._headers(), "Content-Type": "application/json"},
            json=payload,
            timeout=60,
        )
        r.raise_for_status()
        return r.json()

    def get_order(self, order_id: str) -> dict[str, Any]:
        """Poll order status. Returns ordersCount, shipments, targetDeliveryDate."""
        r = requests.get(
            f"{API_BASE}/orders/{order_id}/v1",
            headers=self._headers(),
            timeout=30,
        )
        r.raise_for_status()
        return r.json()


if __name__ == "__main__":
    # Smoke test — prints token ok then exits.
    client = ShapewaysClient.from_env()
    print("OAuth token acquired:", bool(client._get_token()))
