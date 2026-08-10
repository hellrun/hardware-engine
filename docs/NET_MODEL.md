# Net Model

**Status:** Draft

**Target Version:** v0.4.0

---

# Purpose

The Net Model introduces electrical connectivity into Hardware Engine.

Previous versions describe only the physical PCB:

- board
- components
- footprints
- placement

v0.4.0 introduces:

- pads
- nets
- endpoints

This allows the framework to generate electrically meaningful KiCad boards.

---

# Design Goals

The Net Model should:

- describe electrical connectivity
- remain independent from PCB placement
- support reusable circuit blocks
- allow validation before KiCad export
- generate deterministic output

---

# Core Objects

```
Board
    │
    ├── Components
    │       │
    │       └── Pads
    │
    └── Nets
            │
            └── Endpoints
```

---

# Component

A component is a physical object.

Example:

```
R1
```

A component owns one or more pads.

Example:

```
R1

Pad 1

Pad 2
```

The component does **not** know what those pads connect to.

---

# Pad

A pad is an electrical connection point belonging to a component.

Minimum information:

```python
Pad(
    number="1"
)
```

Later versions may include:

- pad name
- shape
- drill
- dimensions
- electrical type

Pads never exist independently.

They always belong to a Component.

---

# Net

A Net represents one electrical connection.

Example:

```
VIDEO_IN
```

A Net contains a collection of endpoints.

Example:

```
VIDEO_IN

J1 Pad 1

↓

R1 Pad 1

↓

TP1 Pad 1
```

---

# Endpoint

An endpoint is simply:

```
(Component, Pad)
```

Example:

```
(R1, Pad 1)
```

---

# Creating Nets

Nets are created explicitly.

Example:

```python
video_in = Net("VIDEO_IN")

video_buffer = Net("VIDEO_BUFFER")

video_out = Net("VIDEO_OUT")
```

Explicit names improve readability.

---

# Connecting Components

Example:

```python
video_in.connect(
    J1.pad(1)
)

video_in.connect(
    R1.pad(1)
)

video_in.connect(
    TP1.pad(1)
)
```

The second side of the resistor becomes:

```python
video_buffer.connect(
    R1.pad(2)
)

video_buffer.connect(
    C1.pad(1)
)
```

---

# Board

The Board owns:

```
Components

Nets
```

Example:

```python
board.add(R1)

board.add(C1)

board.add(video_in)

board.add(video_buffer)
```

---

# Validation

Before exporting, the framework should validate:

✓ Duplicate reference designators

✓ Duplicate net names

✓ Unknown pads

✓ Components outside board

✓ Nets with fewer than two endpoints

✓ Endpoints referencing missing components

Future versions may also detect:

- unconnected pins
- floating inputs
- multiple power sources
- analogue/digital crossings

---

# Relationship to KiCad

KiCad already has a net model.

Hardware Engine simply generates it.

```
Python

↓

Net Model

↓

KiCad Nets

↓

Ratsnest
```

---

# Future Blocks

Circuit blocks expose named nets.

Example:

```python
channel = InputChannel()
```

Internally:

```
J1

↓

R1

↓

C1
```

Externally:

```
channel.video_in

channel.video_out
```

The implementation details remain hidden.

---

# Guiding Principles

Components describe physical hardware.

Pads describe electrical interfaces.

Nets describe connectivity.

Blocks describe reusable circuits.

Each object has one responsibility.

---

# Example

```python
board = Board()

R1 = resistor_0805(
    "R1",
    "49.9R"
)

C1 = capacitor_0805(
    "C1",
    "1uF"
)

video_in = Net("VIDEO_IN")

video_buffer = Net("VIDEO_BUFFER")

video_in.connect(
    R1.pad(1)
)

video_buffer.connect(
    R1.pad(2)
)

video_buffer.connect(
    C1.pad(1)
)

board.add(R1)
board.add(C1)

board.add(video_in)
board.add(video_buffer)
```

This is the minimum complete electrical description required for the exporter to generate KiCad nets.