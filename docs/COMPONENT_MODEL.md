# Component model

`Component` is Hardware Engine's lowest-level reusable physical PCB object.

It separates:

1. **Identity** — reference, value, footprint.
2. **Placement** — X/Y, rotation, side.
3. **Connectivity** — intentionally separate; nets arrive later.

Example:

```python
board.add(
    resistor_0805(
        "R1",
        "49.9R",
        x=15,
        y=39,
        fields={
            "tolerance": "1%",
            "purpose": "input isolation",
        },
    )
)
```

The component carries:

```text
ref       R1
value     49.9R
footprint Resistor_SMD:R_0805_2012Metric
position  (15,39)
rotation  0
layer     F.Cu
kind      resistor_0805
```

Future connectivity model:

```text
Component
    |
    +-- pads

Net
    |
    +-- endpoint(component, pad)
```

This keeps placement/BOM concerns independent from electrical topology.
