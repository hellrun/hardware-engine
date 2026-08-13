# LD-S2 Composite Tap
## Engineering Specification
### Revision A (Prototype)

Status: Draft
Author: David Wilson
Project: Hardware Engine

---

# 1. Purpose

Design an internal PCB for the Pioneer LD-S2 that allows evaluation of multiple analogue composite video tap points without permanently modifying the player.

The PCB shall buffer the selected signal using a high-speed video amplifier and present a stable output suitable for laboratory measurements and external video processing.

---

# 2. Objectives

Rev A exists to answer one engineering question:

> Which internal composite video tap provides the highest quality output?

The board is an engineering prototype.

It is not intended to be the final production design.

---

# 3. Functional Requirements

FR-001
Support three selectable video input taps.

FR-002
Only one tap shall be connected at any time.

FR-003
Provide high-impedance buffering.

FR-004
Provide buffered composite video output.

FR-005
Operate from external ±5 V supply.

FR-006
Require no irreversible modification to the LD-S2.

---

# 4. Electrical Requirements

ER-001
Video bandwidth greater than 20 MHz.

ER-002
Flat frequency response across composite video bandwidth.

ER-003
Output suitable for driving 75 Ω terminated equipment.

ER-004
Stable under all operating conditions.

ER-005
No oscillation.

ER-006
Minimise feedback loop area.

ER-007
Place supply decouplers adjacent to amplifier supply pins.

ER-008
Keep input and output traces physically separated.

ER-009
Maintain continuous analogue ground reference.

ER-010
Protect original player from accidental shorts.

---

# 5. Mechanical Requirements

MR-001
Maximum PCB dimensions:
70 mm × 50 mm

MR-002
Four mounting holes.

MR-003
Internal installation.

MR-004
Readable silkscreen.

MR-005
Accessible measurement points.

---

# 6. Candidate Tap Points

Tap 1

CN13 Pin 3

---

Tap 2

R220 / L203 Junction

---

Tap 3

CN108 Pin 1

---

# 7. Signal Chain

Selected Tap

↓

Input Protection

↓

Series Isolation

↓

AC Coupling

↓

Selection

↓

AD8055 Buffer

↓

Output Network

↓

Measurement Output

---

# 8. Measurement Plan

For each tap:

Measure

• Amplitude

• Frequency response

• Rise time

• Ringing

• Overshoot

• Noise

• Picture quality

Compare all three candidates.

Select the preferred source.

---

# 9. Acceptance Criteria

Rev A is considered successful when:

✓ PCB assembles successfully

✓ Powers correctly

✓ Stable operation confirmed

✓ Buffered output functional

✓ Three tap locations verified

✓ Measurement programme completed

✓ Preferred tap selected

---

# 10. Out of Scope

Rev A does NOT include:

• Subtitle insertion

• FPGA processing

• Network control

• HDMI output

• Automatic source switching

These belong to future revisions.

---

# 11. Future Revisions

Rev B

Selected tap only

Improved analogue layout

Permanent installation

Rev C

Subtitle overlay

Remote control

Network interface

# 12. Design Philosophy

The objective of this PCB is to preserve the original analogue
video characteristics of the Pioneer LD-S2 while introducing the
minimum practical disturbance to the signal path.

Every design decision should favour signal integrity over
implementation convenience.

Where uncertainty exists, preference shall be given to solutions
that are measurable and reversible.