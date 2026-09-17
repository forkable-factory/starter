# How to Fork

60 seconds from "I have an idea" to a working product repo.

## 1. Use this template

On the repo page at [github.com/sinkrest/forkable-factory-starter](https://github.com/sinkrest/forkable-factory-starter), click the green **Use this template** button. Pick a name for your product repo (e.g. `smart-doorbell`, `desk-lamp-v2`). GitHub creates a clean copy under your account.

## 2. Clone your new repo

```bash
git clone https://github.com/YOUR-NAME/YOUR-PRODUCT.git
cd YOUR-PRODUCT
```

## 3. Personalize

Run the one-time init script:

```bash
./init.sh
```

It prompts you for:
- Product name (e.g. "Smart Doorbell")
- Product ID (e.g. "DOOR-001" — used as the stable identifier in `spec.md`, `bom.yaml`, etc.)
- Your name (goes into `spec.md` author field and `LICENSE`)

Then it rewrites placeholders across `spec.md`, `bom.yaml`, `compliance.yaml`, `stage-gate.yaml`, reinitialises the git history (so your repo's first commit is yours, not the template's), and deletes itself.

## 4. Open in your agent environment

Any environment that respects `CLAUDE.md` or equivalent works:
- [Claude Code](https://claude.com/claude-code)
- [Cursor](https://cursor.com)
- [Codex / OpenAI CLI](https://github.com/openai/codex)
- [Aider](https://aider.chat)

The agent reads `CLAUDE.md` first and orients itself to the repo's file taxonomy and agent tasks.

## 5. Fill in the spec

`spec.md` is the source of truth. Everything else derives from it. Open it and replace `<FILL IN: …>` placeholders section by section. You don't need to do it all at once — the agent can help incrementally.

Typical starting move:

> "Fill in `spec.md` Sections 1 and 2 for a [product description]. Ask me follow-up questions if you need detail."

## 6. Generate a first-pass BOM

With the spec populated:

> "Run `agent-tasks/generate-bom-from-spec.md`."

The agent reads `spec.md`, drafts `bom-draft.yaml`, and reports assumptions + gaps. You review, edit, and promote to `bom.yaml` when satisfied.

## 7. Check compliance

```bash
pip install compliance-nav
```

Then:

> "Run `agent-tasks/run-compliance-check.md`."

The tool cross-references your product against 12 EU directives and 9,700+ CPSC recalls, flags applicable directives, and surfaces risk patterns from similar recalled products. Update `compliance.yaml` with the findings.

## 8. Check whether you can advance a stage

> "Run `agent-tasks/check-gate-status.md`."

You get a pass/fail table for the current stage-gate criteria and a blocker list if you're not ready to advance.

## 9. Get quotes from suppliers

Set your API credentials (see [`suppliers/README.md`](../suppliers/README.md)), then either:
- Ask the agent to wire a supplier into a BOM workflow, or
- Call the clients directly: `python suppliers/shapeways.py`, etc.

## 10. Share what you built

When you ship something — even just a prototype — open an issue on the starter repo titled `Fork: <your product>` with a link to yours. The template gets sharper with every real product built from it.

---

If you hit a rough edge, that's a template bug. Open an issue at [sinkrest/forkable-factory-starter](https://github.com/sinkrest/forkable-factory-starter/issues).
