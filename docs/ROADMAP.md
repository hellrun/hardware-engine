# Hardware Engine Roadmap

## Vision

Hardware Engine is a Python-based hardware description framework.

Rather than drawing PCBs directly, the goal is to describe analogue
electronics using reusable engineering concepts and compile those into
KiCad projects, manufacturing outputs and other design artefacts.

The framework focuses on expressing engineering intent rather than
geometric layout.

---

# v0.1 — Foundation ✅

- Board model
- Board outline generation
- Mounting holes
- Coordinate system

---

# v0.2 — Components ✅

- Generic component model
- Standard KiCad footprints
- Passives
- Connectors
- Test points
- Solder jumpers

---

# v0.3 — Electrical Model ✅

- Pads
- Named pins
- Nets
- Net validation
- Electrical connectivity

---

# v0.4 — Reusable Circuits ✅

- Composite Input Channel
- Generic Non-Inverting Amplifier
- Relative placement
- Circuit library

---

# v0.5 — Design Intent

- Constraint model
- Keep-close rules
- Keep-short rules
- Symmetry rules
- Grouping

---

# v0.6 — Layout Engine

- Relative placement engine
- Constraint solver
- Automatic analogue-aware placement
- Component clustering

---

# v0.7 — Routing

- Analogue routing rules
- Differential pairs
- Controlled impedance
- Return-current awareness
- Interactive routing assistance

---

# v0.8 — Manufacturing

- BOM generation
- Assembly drawings
- Pick-and-place
- Fabrication outputs
- DRC integration

---

# v0.9 — Production Boards

- LD-S2 Composite Tap Rev A1
- LaserSub Overlay
- Reference analogue library
- Production-ready examples

---

# v1.0

First production-quality Hardware Engine release.

Capabilities:

- Describe complete analogue circuits in Python
- Generate KiCad PCB projects
- Generate manufacturing outputs
- Built-in analogue design rules
- Constraint-driven placement
- Reusable engineering circuit library


## Design Principles

- Describe intent, not geometry.
- Components are physical devices.
- Circuits are reusable engineering blocks.
- The Board is the intermediate representation.
- Exporters consume the Board; they never modify it.
- Every abstraction must solve a real engineering problem.
- Prefer composition over inheritance.
- The framework should encode engineering knowledge rather than automate drawing.