from __future__ import annotations
import argparse
from pathlib import Path
from hdf.exporters import KiCadPCBExporter
from hdf.loader import load_board

def _build(project_path: Path) -> int:
    board = load_board(project_path)
    project_name = project_path.parent.name
    output = Path("output") / f"{project_name}_rev_a1.kicad_pcb"
    KiCadPCBExporter().export(board, output)
    print(f"Generated: {output}")
    print(
        f"Board: {board.width:g} x {board.height:g} mm, "
        f"{board.layers} layers, "
        f"{len(board.mounting_holes)} mounting holes, "
        f"{len(board.components)} components"
    )
    return 0

def main() -> int:
    parser = argparse.ArgumentParser(prog="hardware-engine")
    sub = parser.add_subparsers(dest="command", required=True)
    build = sub.add_parser("build", help="Generate a KiCad PCB")
    build.add_argument("project", type=Path)
    args = parser.parse_args()
    return _build(args.project) if args.command == "build" else 1

if __name__ == "__main__":
    raise SystemExit(main())
