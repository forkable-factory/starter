# Product Specification: <FILL IN: Product name>

**Product ID:** <FILL IN: e.g. MUG-001, LAMP-001, PCB-001>
**Revision:** 0.1
**Date:** <FILL IN: YYYY-MM-DD>
**Status:** Draft
**Author:** <FILL IN: Your name>

> This file is the single source of truth for what you're building.
> Fill every section. If a section doesn't apply, write "N/A — <reason>".
> An agent reading this file should be able to draft the BOM (`bom.yaml`) and
> check compliance (`compliance.yaml`) from this spec alone.

---

## 1. Product Overview

### 1.1 Description

<FILL IN: One paragraph. What is this product? What does it do? Who uses it and how?>

### 1.2 Target User

<FILL IN: Who is this for? Be specific — demographic, context, job-to-be-done.>

### 1.3 Target Market

<FILL IN: Primary region(s) for sale. Determines which compliance directives apply.
Example: "EU (primary), US (secondary). All units must meet EU regulatory requirements.">

### 1.4 Product Architecture

<FILL IN: Physical architecture of the product. How many assemblies? How do they connect?
List each top-level assembly and what it contains. This maps 1:1 to `bom.yaml` assemblies.>

---

## 2. Functional Requirements

> Every "Must" requirement should trace to at least one BOM component.
> Use the ID column in `bom.yaml` component.compliance or notes fields to trace.

| ID | Requirement | Priority | Rationale |
|---|---|---|---|
| FR-01 | <FILL IN> | Must | <Why this matters> |
| FR-02 | <FILL IN> | Must | <Why this matters> |
| FR-03 | <FILL IN> | Should | <Why this matters> |

Priority legend: Must (ship-blocking) / Should (v1 goal) / Could (stretch) / Won't (out of scope).

---

## 3. Physical Requirements

### 3.1 Dimensions & Weight

<FILL IN: Overall dimensions, weight targets. Drives packaging + shipping cost.>

### 3.2 Materials

<FILL IN: Primary materials. Drives RoHS, REACH, food-contact, and recyclability compliance.>

### 3.3 Environment

<FILL IN: Operating temperature range, humidity, IP rating if relevant.>

---

## 4. Electrical Requirements

<FILL IN: If no electronics, write "N/A — mechanical product only" and skip to Section 5.>

### 4.1 Power

<FILL IN: Voltage, current, total power, source (mains / USB / battery / etc).>

### 4.2 Safety

<FILL IN: Fuses, thermal protection, ingress protection, fault handling.>

### 4.3 Wireless (if any)

<FILL IN: Bluetooth / Wi-Fi / any radio. If present, RED directive applies (see compliance.yaml).>

---

## 5. User Interface

<FILL IN: Physical controls, indicators, and any app/voice/remote interfaces.>

---

## 6. Compliance Requirements

> This section declares the regulatory envelope. `compliance.yaml` is the evidence tracker.

### 6.1 Target Markets

<FILL IN: List each market. Each market implies a compliance regime.>

### 6.2 Applicable Directives (EU)

<FILL IN: List directives you expect to need. Pre-populated in `compliance.yaml`.
Delete any that don't apply. Common examples:
- CE Marking (umbrella)
- LVD (Low Voltage Directive) — mains or >50V AC / 75V DC
- EMC — anything electronic that emits or receives EM energy
- RoHS — restriction of hazardous substances in electrical/electronic equipment
- REACH — chemical substances
- WEEE — end-of-life recycling
- RED — radio equipment
- GPSD — general product safety (umbrella, always applies to consumer)
- Food Contact Reg (EC) 1935/2004 — anything touching food or drink
- Toy Safety — products designed for children
- Packaging Directive — all packaging
- Battery Regulation — if any battery>

### 6.3 Voluntary / Stretch

<FILL IN: Standards you plan to meet even if not mandatory. Example: UL certification, EPEAT.>

---

## 7. Manufacturing

### 7.1 Target Volume

<FILL IN: Launch MOQ, year-1 volume target. Drives tooling amortisation math.>

### 7.2 Supplier Strategy

<FILL IN: In-house / Contract manufacturer / Distributed (via manufacturing APIs). The
`suppliers/` directory has pre-wired clients for Shapeways, PCBWay, and JLCPCB.>

### 7.3 Assembly

<FILL IN: Where is final assembly? Who does it?>

---

## 8. Economics

| Metric | Target | Notes |
|---|---|---|
| Unit COGS (at MOQ) | <FILL IN: €X.XX> | Maps to `bom.yaml` total |
| Target retail | <FILL IN: €XX.XX> | DTC or wholesale? |
| Gross margin | <FILL IN: ≥ XX%> | Before shipping, returns, marketing |
| Tooling (one-time) | <FILL IN: €X,XXX> | Amortise over year-1 volume |
| Compliance testing (one-time) | <FILL IN: €X,XXX–X,XXX> | From `compliance.yaml` cost_estimate |

---

## 9. Open Questions

<FILL IN: Known unknowns, risks, assumptions to validate. Good agents target these first.>

---

## 10. Revision History

| Rev | Date | Author | Summary |
|---|---|---|---|
| 0.1 | <YYYY-MM-DD> | <Name> | Initial draft |
