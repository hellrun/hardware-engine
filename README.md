# hardware-engine

A small Python hardware-description framework that generates editable KiCad PCB files from engineering intent.

The first acceptance project is the Pioneer LD-S2 / LD-X1 composite tap development board.

## Current milestone — v0.2.0

The framework now has a generic `Component` model and can place its first physical component: an 0805 resistor.

The generated LD-S2 development board contains:

- 70 × 50 mm board outline
- four 3.2 mm NPTH mounting holes
- one 0805 resistor (`R1`)
- explicit component position, rotation and layer
- standard KiCad footprint identifier stored as component metadata

No nets or routing are generated yet.

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"

hardware-engine build projects/ld_s2_tap/board.py
pytest -q
```

Generated board:

```text
output/ld_s2_tap_rev_a1.kicad_pcb
```

## Roadmap

- v0.1.0 — board + mounting holes
- **v0.2.0 — generic component model + first 0805 resistor**
- v0.3.0 — capacitor, connector and test-point primitives
- v0.4.0 — explicit electrical nets + clean ratsnest
- v0.5.0 — reusable composite-video input block
- v0.6.0 — AD8055 video amplifier block
- v0.7.0 — complete LD-S2 tap Rev-A1 placement
