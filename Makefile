.PHONY: setup test build drc clean

setup:
	python3 -m venv .venv
	. .venv/bin/activate && pip install -e ".[dev]"

test:
	. .venv/bin/activate && pytest -q

build:
	. .venv/bin/activate && hardware-engine build projects/ld_s2_tap/board.py

drc:
	kicad-cli pcb drc \
		--output output/ld_s2_tap_rev_a1-drc.txt \
		--exit-code-violations \
		output/ld_s2_tap_rev_a1.kicad_pcb

clean:
	rm -f output/*.kicad_pcb output/*-drc.txt
