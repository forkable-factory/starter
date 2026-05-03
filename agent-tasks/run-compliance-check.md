# Agent Task: Run Compliance Check

**Task ID:** AT-004
**Type:** External-tool invocation
**Inputs:** `compliance.yaml` (or a product YAML compatible with compliance-nav)
**Output:** Structured compliance report with risk flags from recall data

---

## Prompt

You are running a compliance safety check on this product using the open-source `compliance-nav` CLI (part of the Forkable Factory project). It cross-references the product's declared directives against:
- 12 EU directives with structured applicability rules
- 9,700+ CPSC product recalls (to flag known failure patterns in similar products)

### Setup (once per environment)

```bash
pip install compliance-nav
```

If the PyPI package is unavailable or fails, fall back to:

```bash
git clone https://github.com/forkable-factory/compliance-navigator.git
cd compliance-navigator && pip install -e . && cd -
```

### Prepare the input

`compliance-nav` accepts a product YAML with this minimal shape:

```yaml
name: <product name>
type:
  - consumer_electronics   # or: heating_device, toy, food_contact_article, etc.
market: EU                 # EU | US | global
voltage: 5                 # V DC, if electrical
materials:
  - stainless_steel_304
  - ceramic
  - food_grade_silicone
has_battery: false
has_radio: false
food_contact: true
```

If this file does not yet exist, generate it by reading `spec.md` + `bom.yaml` and writing a summary to `product-summary.yaml`. Use your best judgment for the `type` list — `compliance-nav` has a known taxonomy; pick the closest match.

### Run the check

```bash
compliance-nav check --file product-summary.yaml --format markdown > compliance-report.md
```

Or, for machine consumption:

```bash
compliance-nav check --file product-summary.yaml --format json > compliance-report.json
```

### Parse the output

The report contains:
- **Applicable directives** — which EU directives apply to this product.
- **Referenced standards** — the harmonised standards under each directive.
- **Cost estimate** — projected testing + certification cost.
- **Risk notes** — flagged patterns from similar recalled products.

### What to do with it

1. For every `Applicable directive` in the report, confirm it's present in `compliance.yaml` with `status: pending` or better. If it's missing from `compliance.yaml`, ADD it.
2. For every `Risk note`, add a note to the relevant component in `bom.yaml` under `notes:` so future readers see the failure pattern to avoid.
3. Summarise cost estimates and update `spec.md` Section 8 "Compliance testing (one-time)" cell.

### Output format

Return:
- Path to the report file you generated
- Directives added to `compliance.yaml` (if any)
- Risk notes added to `bom.yaml` (if any)
- Human-readable summary of the top 3 concerns

### If compliance-nav is unavailable

Report the specific failure (network, version, etc.) and fall back to a manual directive walk-through: read each directive in `compliance.yaml`, check applicability against the product, and mark `not_applicable` where justified.
