# Pre-wired Suppliers

Three supplier API clients. These are the three vendors that scored highest on the **State of Manufacturing APIs** probe — the ones whose APIs an agent can actually use end-to-end without a browser step.

| Vendor | Category | Probe score | Why pre-wired |
|---|---|---|---|
| [Shapeways](shapeways.py) | 3D printing | 88 / 100 | Full upload→quote→order→payment via REST. Includes DfM feedback. OAuth self-serve. |
| [PCBWay](pcbway.py) | PCB fabrication | 65 / 100 | Parameter-based synchronous quoting. Gerber upload. 4-step order flow with partner-balance mode for full automation. |
| [JLCPCB](jlcpcb.py) | PCB + 3DP + components | — | Four APIs total (PCB, stencil, 3D printing, LCSC components). Most coverage of any single vendor. |

## Why only three

The probe covers seven vendors (Xometry, Protolabs, Hubs, PCBWay, JLCPCB, Shapeways, Fictiv). Four are deliberately **not** wired in:

- **Xometry** — Developer API is supplier-side only (the Workcenter API for job boards and offers). Buyer-side quoting is web-only.
- **Protolabs** — No public API despite being the largest digital manufacturer. Their 2021 acquisition of Hubs killed the most promising manufacturing API.
- **Hubs (formerly 3D Hubs)** — Teleport API is deprecated with no replacement.
- **Fictiv** — Closed ecosystem; quoting requires an account rep.

The live leaderboard is at [romanmartins.com/manufacturing-apis](https://romanmartins.com/manufacturing-apis) and the methodology is documented at [github.com/forkable-factory/api-probe-spec](https://romanmartins.com/api-probe-rss.xml). Rankings update weekly — if someone launches a better API, this scaffold's supplier list should update with it.

## Auth

Each client reads credentials from environment variables. No `.env` file is committed — `init.sh` adds `.env` to `.gitignore` so you can store keys locally.

```bash
# Shapeways — self-serve OAuth at developers.shapeways.com
export SHAPEWAYS_CLIENT_ID="..."
export SHAPEWAYS_CLIENT_SECRET="..."

# PCBWay — partner account at partner.pcbway.com
export PCBWAY_API_KEY="..."
export PCBWAY_API_SECRET="..."   # HMAC signing for some endpoints

# JLCPCB — request API access at jlcpcb.com/api
export JLCPCB_APP_KEY="..."
export JLCPCB_APP_SECRET="..."
export JLCPCB_CUSTOMER_CODE="..."
```

## Using from an agent

Each client has a `from_env()` constructor and a smoke test in `if __name__ == "__main__":`. An agent can run a smoke test to confirm credentials before attempting real work:

```bash
python suppliers/shapeways.py   # prints "OAuth token acquired: True"
```

Then wire the client into an agent task. Example:

```python
from suppliers.shapeways import ShapewaysClient

def quote_plastic_parts(bom):
    client = ShapewaysClient.from_env()
    for component in bom:
        if component["category"] == "3d_printed":
            model_id = client.upload_model(component["cad_file"])
            price = client.get_price(model_id)
            component["unit_cost_from_api"] = price
    return bom
```

## If you use a different vendor

Copy one of these files as a template. Keep the `from_env()` pattern and the smoke-test block. If your vendor covers a category not in the probe (CNC, injection moulding, sheet metal), consider opening an issue at the probe's methodology repo — the probe can grow.
