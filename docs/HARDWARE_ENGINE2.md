# Hardware Engine 2

## Mission

Hardware Engine is a constraint-driven PCB synthesis engine.

The user describes electronic intent.

Hardware Engine generates a manufacturable PCB.

---

## Design Pipeline

Circuit
    ↓
Patterns
    ↓
Constraints
    ↓
Placement
    ↓
Routing
    ↓
Verification
    ↓
Export

---

## Core Principles

1. Intent over coordinates
2. Placement before routing
3. Constraints over heuristics
4. Verification is part of synthesis
5. Patterns encapsulate engineering knowledge

---

## Layer Responsibilities

Circuit
    Defines topology.

Patterns
    Define engineering knowledge.

Placement
    Determines component positions.

Routing
    Connects components.

Verification
    Confirms engineering rules.

Export
    Produces manufacturing data.

---

## Current Status

✔ Component model
✔ Nets
✔ KiCad exporter
✔ Constraint checking
✔ OutputRouter
✔ FeedbackRouter
✔ PowerRouter

Next:

□ Placement Engine
□ Overlap detection
□ Constraint solving
□ Placement optimisation