# CLAUDE.md

> Agent orientation for this product repository.
> Read this first. It tells you what lives where and which task to run for which question.

---

## What this repo is

This is a **forkable hardware product workspace** — a scaffold generated from the [Forkable Factory Starter Kit](https://github.com/sinkrest/forkable-factory-starter). The thesis: *physical products should be developed the way software is.* That means the spec, the BOM, the compliance matrix, and the stage-gate workflow all live as structured files you can read, reason over, and act inside of.

Your job, as the agent working inside this repo, is to help a human move this product from concept to shipped units. You do that by reading the structured files, running the agent tasks defined in `agent-tasks/`, and keeping the files consistent with each other.

## File taxonomy

| File | Kind | What lives in it |
|---|---|---|
| `spec.md` | Source of truth | Product specification — functional, physical, electrical, compliance, economics. Human-authored (with agent help). |
| `bom.yaml` | Derived | Bill of materials. Every component should trace to a `spec.md` requirement. |
| `bom-schema.yaml` | Contract | JSON Schema (as YAML). Any valid BOM conforms to this. |
| `compliance.yaml` | Derived | Regulatory directives mapped to components, evidence, and status. |
| `stage-gate.yaml` | Workflow | State machine for product development. Defines current stage and the criteria to advance. |
| `agent-tasks/*.md` | Prompts | Reusable prompt templates for specific jobs (review, generate, check). |
| `suppliers/*.py` | Code | API clients for Shapeways, PCBWay, JLCPCB (top scorers from the API probe). |
| `docs/*.md` | Human docs | Thesis, fork guide, external example links. |

## Which task for which question

When the human asks you something, match their question to the right agent task:

| Human asks… | Run this task | Why |
|---|---|---|
| "Does my BOM actually cover the spec?" | `agent-tasks/review-spec-bom.md` | Cross-checks spec ↔ BOM coverage, flags gaps, electrical consistency, compliance mapping, cost sanity. |
| "Generate a first-pass BOM from the spec" | `agent-tasks/generate-bom-from-spec.md` | Produces `bom-draft.yaml` (not `bom.yaml` — draft is for review first). |
| "Am I ready to advance to the next stage?" | `agent-tasks/check-gate-status.md` | Evaluates `stage-gate.yaml` criteria against repo state, outputs pass/fail + blockers. |
| "What regulations apply?" / "What could go wrong?" | `agent-tasks/run-compliance-check.md` | Invokes `compliance-nav` CLI (installs it via `pip` if not present) and cross-references 9,700+ CPSC recalls. |
| "Get me a quote on these parts" | Use `suppliers/*.py` directly | Each client has `from_env()` + smoke test. Set env vars first. |

If the question doesn't match a task cleanly, answer it directly — but then ask the human whether the pattern is worth adding as a new agent task (so the next person doesn't re-invent it).

## Rules for editing files

1. **`spec.md` is the source of truth.** BOM, compliance, and stage-gate are derived from it. If the spec changes, propagate the change downstream.
2. **Never edit `bom-schema.yaml`** unless you are deliberately evolving the schema. If you need a new field in `bom.yaml`, first add it to the schema.
3. **`compliance.yaml` IDs are stable.** `CR-01` through `CR-13` match the directive IDs used in `compliance-nav`. Adding a new directive? Add it at `CR-14+`, don't renumber.
4. **When generating a BOM, write to `bom-draft.yaml` first.** Only promote to `bom.yaml` after human review.
5. **Environment variables are read at call time.** If a `suppliers/*.py` client raises because a var is missing, tell the human exactly which var, don't guess.
6. **Stay in the repo.** If you need external data (API probe scores, compliance data), first check whether it's already cached in this repo. Only go to the network when necessary.

## Stage-gate awareness

Before making significant changes, read `stage-gate.yaml` → `current_stage`. Different stages imply different priorities:

- **S0 Concept** — fill in `spec.md`, draft `bom.yaml`, sketch `compliance.yaml`. Everything is cheap to change.
- **S1 Development** — prototyping and RFQs. Supplier fields in `bom.yaml` should be getting firmer.
- **S2 Pilot** — tooling and first-article inspection. BOM should be nearly frozen.
- **S3 Production** — DoC signed, compliance evidence filed. Changes are expensive.
- **S4 Ship** — in-market. Monitor, don't change.
- **S5 EOL** — archive the repo.

When in doubt, run `agent-tasks/check-gate-status.md` — it tells you where you are and what's blocking progress.

## Starter-kit provenance

This repo was generated from [github.com/sinkrest/forkable-factory-starter](https://github.com/sinkrest/forkable-factory-starter). If you (agent or human) notice a pattern that would be useful for every future fork, open a pull request against the starter. The goal is a template that gets sharper with every real product built from it.

A reference implementation — a USB-C heated mug developed entirely in this format — lives at [github.com/sinkrest/reference-impl](https://github.com/sinkrest/reference-impl). When in doubt about how a file should look when it's "done," compare to the reference.

---

*Forkable Factory — physical products, the way software is.*
