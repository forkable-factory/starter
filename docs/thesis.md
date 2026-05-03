# Thesis

> Physical products should be developed the way software is.

In software, a team clones a repo and starts shipping. The spec is a file. The dependencies are a file. The tests are files. The whole system is legible to a new engineer — and, increasingly, to an agent.

In hardware, none of this is true. The spec is in Word. The BOM is in Excel. Compliance lives in a PDF binder in someone's office. The stage-gate is a slide deck. The tribal knowledge is in a retiring engineer's head. When that person leaves, the product doesn't fork. It dies.

## Three ingredients are converging

**1. Agentic environments.** Folders are becoming reasoning substrates. A repo of structured files is a workspace an agent can navigate, review, and extend. Claude Code, Cursor, Codex, Aider — they all treat the filesystem as first-class context. This works for code. It works just as well for a product repo, *if* the files are structured.

**2. Distributed manufacturing APIs.** Supply chains are becoming curl requests — slowly. Shapeways lets you upload an STL and get a price in JSON. PCBWay lets you parameter-quote a board synchronously. JLCPCB gives you PCBs, 3D prints, and a component catalog over four APIs. Xometry and Protolabs are further behind, but the direction is clear.

**3. Compliance as code.** Regulations are increasingly authored in ways that can be structured. The EU's directive corpus is freely available. The FDA publishes 510(k) submissions. CE marking, RoHS, REACH — all of these can be encoded as YAML rules with applicability predicates and evidence requirements. The [Compliance Navigator](https://github.com/forkable-factory/compliance-navigator) project turns this from theory into a CLI: `compliance-nav check --file product.yaml`.

## When they land in the same place

When a product repo contains (a) an agent-readable spec, (b) API-addressable suppliers, and (c) a compliance checklist an agent can evaluate, a single engineer plus an agent can do what used to require a team: move from concept to manufactured units in weeks.

That's the forkable factory. Not a physical factory — a pattern. A way of organising the work so the work can be cloned, forked, and inherited.

## The bet

Hardware product development will bifurcate. Teams that stay in Word / Excel / PDF will continue to move at the speed of binders. Teams that move their spec, BOM, and compliance into repos will move at the speed of software — with an agent doing the grunt work.

This starter kit is the smallest possible on-ramp. Clone it, fill in `spec.md`, and start.

---

Longer version: [romanmartins.com/blog/the-forkable-factory](https://romanmartins.com/blog/the-forkable-factory).
