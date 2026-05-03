# Agent Task: Check Stage-Gate Status

**Task ID:** AT-003
**Type:** Evaluation
**Inputs:** `stage-gate.yaml`, `spec.md`, `bom.yaml`, `compliance.yaml`
**Output:** Pass/fail table for current stage gate + blocker list

---

## Prompt

You are a product development lead evaluating whether this product is ready to advance to the next stage gate.

Read `stage-gate.yaml` first. Find the `current_stage`. That's the stage whose gate you will evaluate.

For each criterion in `stages[].gate.criteria` for the current stage, evaluate it against the repo and report pass/fail.

### How to evaluate each criterion type

- **`type: file_check`** — Open the file named in `file:`. If the criterion says "exists with all sections populated," confirm the file has no `<FILL IN>` placeholders remaining. If it says "validates against schema," use `python3 -c "import yaml, jsonschema; ..."` style validation where relevant.

- **`type: value_check`** — Open the file, find the relevant value (COGS total, margin, cost estimate), compare to the target. Report the actual value and whether it meets the target.

- **`type: field_check`** — Check for the presence and content of specific fields (e.g., "no directive.status == 'blocked'"). Scan all entries.

- **`type: manual_check`** — You cannot fully verify this from files alone. Read the surrounding context and the `notes:` in relevant files to make a best-effort assessment. Explicitly flag that human verification is required.

### Output format

Produce a markdown table:

| ID | Criterion | Status | Detail |
|---|---|---|---|
| G0-01 | Spec exists and is complete | ✅ PASS | spec.md has no `<FILL IN>` remaining |
| G0-02 | BOM exists with cost estimate | ⚠️ PARTIAL | bom.yaml validates but total COGS not calculated |
| G0-03 | COGS within target | ❌ FAIL | Actual €14.20 > target €13.20 |

Then a summary:

- **Blockers:** List of failing criteria that block advancing to the next stage.
- **Warnings:** Criteria that are borderline or depend on manual verification.
- **Recommendation:** `ADVANCE` if all pass, `HOLD` if any blocker, `ESCALATE` if manual checks dominate.

### After you finish

If the recommendation is `HOLD`, also produce a bulleted list of concrete next actions to unblock each failing criterion. These should be specific enough that a human or another agent can execute them directly.
