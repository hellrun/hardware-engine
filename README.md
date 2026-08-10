# hardware-engine

## v0.3.0

Adds the primitive physical component vocabulary required for the first LD-S2 tap input stage.

Build:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest -q
hardware-engine build projects/ld_s2_tap/board.py
```

Open `output/ld_s2_tap_rev_a1.kicad_pcb` in KiCad.
