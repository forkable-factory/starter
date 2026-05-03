# Agent Task: Generate BOM from Spec

**Task ID:** AT-002
**Type:** Generation
**Inputs:** `spec.md`, `bom-schema.yaml`
**Output:** `bom-draft.yaml` — a first-pass bill of materials

---

## Prompt

You are a product engineer generating an initial bill of materials from a product specification.

Read the following files:
- `spec.md` — product specification (functional, physical, electrical, compliance, economics)
- `bom-schema.yaml` — the structural contract any valid BOM must satisfy

Your output: `bom-draft.yaml`, a complete first-pass BOM that could be handed to a senior engineer for review.

### Rules

1. **Structural conformance.** Your output MUST validate against `bom-schema.yaml`. Every required field must be present. Field names must match exactly.

2. **Assembly decomposition.** Break the product into top-level assemblies matching `spec.md` Section 1.4 (Product Architecture). Each assembly gets its own entry in `assemblies:`.

3. **Component coverage.** For each Must-priority functional requirement in `spec.md` Section 2, identify the physical component(s) needed to fulfil it. Every Must requirement must map to at least one component. No orphans — no component without a spec justification in the `notes` field.

4. **Supplier placeholders.** Where you can identify a specific supplier or part number with confidence, fill it in. Where you cannot, use `"TBD"` for the supplier name and add a note explaining what's needed to resolve it.

5. **Cost estimates.** Use realistic unit-cost estimates at the MOQ specified in `spec.md` Section 7.1. Round to two decimals. If a cost is highly uncertain, reflect that in the `notes` field.

6. **Compliance mapping.** For each component, populate the `compliance:` field with directive IDs from `compliance.yaml` (e.g. `CR-05` for RoHS, `CR-06` for REACH). If the component is food-contact, include `CR-11`. If it contains a battery, include `CR-13`. Etc.

7. **Total.** At the end of the file, in a `notes:` comment block, compute:
   - Total component count
   - Total unit COGS at MOQ
   - Comparison to the target in `spec.md` Section 8

### Output

Write the BOM to `bom-draft.yaml` (not `bom.yaml` — the draft is for human review before promotion). Also produce a short commentary at the end listing:
- Assumptions you made
- Components you were unsure about
- Suggested next steps (what RFQs to send, what tests to run)

### After you finish

A human will review `bom-draft.yaml` against `spec.md`. To help them, run `agent-tasks/review-spec-bom.md` on your own draft and include the findings in your commentary. If your review surfaces a BLOCKER, flag it clearly.
