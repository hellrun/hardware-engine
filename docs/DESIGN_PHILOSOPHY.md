# Hardware Engine

> A Hardware Description Framework for generating high-quality KiCad PCB projects from engineering intent.

---

# Why?

Most PCB design tools focus on drawing circuits.

This project focuses on describing hardware.

Instead of manually placing components and routing every board from scratch, the objective is to describe the engineering intent in Python and allow the framework to generate a reproducible KiCad project.

The generated KiCad project is then reviewed, refined and manufactured in the normal way.

The framework does not replace KiCad.

It complements KiCad.

---

# Philosophy

This project follows the same philosophy that Infrastructure as Code brought to systems engineering.

Instead of describing the implementation, we describe the desired hardware.

Example:

```python
VideoInput()

↓

Connector

↓

49R9 isolation resistor

↓

AC coupling capacitor

↓

Selection jumper
```

rather than manually placing four individual components every time.

---

# Design Goals

The framework should:

- Generate editable KiCad projects
- Produce deterministic output
- Be completely reproducible
- Be version controllable
- Encode engineering best practice
- Reduce repetitive CAD work
- Never hide the generated PCB from the designer

---

# Design Principles

## 1. Hardware Intent

The framework should describe *what* the hardware is.

Not *how* the PCB is drawn.

Example:

```python
VideoBuffer(
    amplifier="AD8055",
    gain=2
)
```

instead of

```python
place(U1, 45, 23)

place(R7, 44, 17)

place(R6, 52, 17)
```

---

## 2. Human Review

Every generated board is intended to be opened in KiCad.

The designer remains responsible for reviewing:

- placement
- routing
- DRC
- ERC
- manufacturing

The framework assists.

It does not replace engineering judgement.

---

## 3. Incremental Development

The framework grows only when required by a real project.

Features are not added speculatively.

Current development sequence:

```
Blank PCB

↓

Mounting holes

↓

Footprints

↓

Components

↓

Nets

↓

Placement

↓

Constraints

↓

Generated PCB

↓

Manual routing

↓

Manufacture
```

---

## 4. Reusable Engineering Knowledge

Engineering knowledge should exist as code.

For example:

Instead of documenting

> Keep feedback loop short

the framework should understand

```python
FeedbackLoop(
    minimise_length=True
)
```

Likewise

```python
Decoupling(
    maximum_distance=2mm
)
```

or

```python
VideoOutput(
    impedance=75
)
```

The framework should encode good engineering practice.

---

# Source of Truth

Python source is the source of truth.

Generated KiCad files are build artefacts.

```
Python

↓

Generated KiCad

↓

Reviewed

↓

Manufactured
```

The generated PCB should never become the authoritative design.

---

# Development Philosophy

Small steps.

Every milestone should produce something useful.

Example progression:

```
v0.1

Blank PCB

↓

v0.2

One resistor

↓

v0.3

Input block

↓

v0.4

Video amplifier

↓

v0.5

Complete LD-S2 Tap board
```

Every version should remain functional.

---

# Real Projects Drive Development

The framework exists to solve real engineering problems.

Current projects include:

- Pioneer LD-S2 Composite Tap
- LaserSub Hardware Overlay
- Future LaserDisc RF Capture hardware

If a feature is not required by a real project, it probably should not exist.

---

# Architecture

```
Project

↓

Board

↓

Blocks

↓

Components

↓

Footprints

↓

Constraints

↓

Exporter

↓

KiCad PCB
```

The framework should remain modular.

Boards should describe systems.

Blocks should describe reusable circuitry.

Components should describe physical devices.

---

# Long-Term Vision

Eventually the framework should understand common hardware structures.

Examples:

```
VideoInput()

VideoBuffer()

SyncSeparator()

ADC()

FPGA()

PowerRail()

TestPoint()

GroundPlane()
```

rather than collections of individual passive components.

---

# KiCad Relationship

KiCad remains the PCB editor.

The workflow is:

```
Python

↓

Generate PCB

↓

Open in KiCad

↓

Review

↓

Route

↓

DRC

↓

Gerbers

↓

Manufacture
```

KiCad is not being replaced.

It is becoming the implementation environment.

---

# Engineering Philosophy

The framework should help engineers produce better boards.

It should never encourage engineers to stop thinking.

Good PCB layout is an engineering discipline.

The framework should automate repetitive work while preserving engineering judgement.

---

# Project Motto

> Describe the hardware.
>
> Encode the engineering.
>
> Generate the implementation.