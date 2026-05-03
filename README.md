# Forkable Factory — Starter Kit

> Clone a factory. Fork a product. Ship the files an agent can read.

Physical products should be developed the way software is. This is the template.

<!-- DEMO_GIF_PLACEHOLDER — replaced after `vhs demo.tape` in launch prep -->

---

## What this is

A GitHub template repository for hardware products. Click **Use this template** above, clone your new repo, run `./init.sh`, and you have a working product workspace your agent (Claude Code, Cursor, Codex, whatever) can navigate, reason over, and act inside of.

The idea: the files *are* the product. Not a spec in Word, a BOM in Excel, compliance in a PDF binder, and a stage-gate in someone's head. One repo. All versioned. All readable. All forkable.

## What's in the box

| File | What it is |
|---|---|
| `spec.md` | Product specification template — functional, physical, electrical, compliance, economics |
| `bom.yaml` | Bill of materials scaffold — one assembly, schema-valid, ready to fill in |
| `bom-schema.yaml` | JSON Schema (as YAML) — defines what a valid BOM looks like |
| `compliance.yaml` | Compliance checklist — 12 EU directives mapped to your components, evidence, and status |
| `stage-gate.yaml` | Product development workflow as a state machine — 6 stages, gate criteria an agent can evaluate |
| `CLAUDE.md` | Agent orientation — what to read, which task prompt to use for which question |
| `agent-tasks/` | Four ready-to-run prompts: review, generate-BOM, check-gate, compliance-check |
| `suppliers/` | Pre-wired API clients for the three most agent-accessible manufacturers |
| `docs/` | Thesis, fork guide, example forks |
| `init.sh` | One-time personalization — prompts for product name, rewrites placeholders, deletes itself |

## Why these three suppliers

The [State of Manufacturing APIs leaderboard](https://romanmartins.com/manufacturing-apis) scores seven distributed-manufacturing vendors weekly on eight dimensions of agent-readiness. The three wrappers in `suppliers/` (`shapeways.py`, `pcbway.py`, `jlcpcb.py`) are the current top scorers — the vendors whose APIs an agent can actually use end-to-end without a browser. Xometry, Protolabs, Hubs, and Fictiv are deliberately *not* wired in because the probe showed their APIs are supplier-side only, deprecated, or absent.

The leaderboard updates every Monday. If rankings shift, this starter updates.

## Quick start

```bash
# 1. Click "Use this template" above
# 2. Clone your new repo
git clone https://github.com/YOUR-NAME/YOUR-PRODUCT.git
cd YOUR-PRODUCT

# 3. Personalize
./init.sh

# 4. Open in your agent environment (Claude Code, Cursor, ...)
#    The agent reads CLAUDE.md first and orients itself.

# 5. Fill in spec.md, then:
#    - Ask the agent to run `agent-tasks/generate-bom-from-spec.md`
#    - Ask the agent to run `agent-tasks/review-spec-bom.md`
#    - Ask the agent to run `agent-tasks/check-gate-status.md`
#    - Install `compliance-nav` and run `agent-tasks/run-compliance-check.md`
```

60 seconds from click to working repo.

## Proof this works

- **Reference implementation:** [github.com/forkable-factory/reference-impl](https://github.com/forkable-factory/reference-impl) — a USB-C heated mug developed entirely as structured files. 26 components, 9 EU directives, 6 stage-gates, agent-generated BOM that matched the human BOM at 96%.
- **Compliance engine:** [github.com/forkable-factory/compliance-navigator](https://github.com/forkable-factory/compliance-navigator) — open-source regulatory guidance over 12 EU directives and 9,700+ CPSC recalls. `pip install compliance-nav`.
- **API leaderboard:** [romanmartins.com/manufacturing-apis](https://romanmartins.com/manufacturing-apis) — weekly scores for seven manufacturing APIs. [RSS](https://romanmartins.com/api-probe-rss.xml).

## The thesis

Three ingredients are converging:

1. **Agentic environments** — folders that become reasoning substrates. A product repo with structured files is a workspace an agent can navigate, review, and extend.
2. **Distributed manufacturing APIs** — supply chains as curl requests. Shapeways, PCBWay, JLCPCB already have agent-usable APIs. The gap between "API exists" and "agent can use it" is closing.
3. **Compliance as code** — standards as structured files, test protocols as scripts. Instead of a binder, a YAML file that maps directives to components and tracks evidence status.

When these three land in the same place, a single engineer plus an agent can move a hardware product from spec to manufactured units in a workflow that used to need a whole team.

Longer version: [romanmartins.com/blog/the-forkable-factory](https://romanmartins.com/blog/the-forkable-factory).

## Fork it, then tell us

If you fork this and build something, open an issue on this repo titled `Fork: <your product>` with a link. We'll add it to `docs/examples.md` so the next person knows the template is alive.

## License

MIT. Do anything. Attribution appreciated, not required.

---

*Part of [The Forkable Factory](https://romanmartins.com/blog/the-forkable-factory) — physical products, the way software is.*
