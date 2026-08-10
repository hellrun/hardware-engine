import argparse
from pathlib import Path
from hdf.loader import load_board
from hdf.exporters import KiCadPCBExporter

def main():
    parser = argparse.ArgumentParser(prog="hardware-engine")
    sub = parser.add_subparsers(dest="cmd", required=True)
    build = sub.add_parser("build")
    build.add_argument("project", type=Path)
    args = parser.parse_args()
    board = load_board(args.project)
    out = Path("output") / f"{args.project.parent.name}_rev_a1.kicad_pcb"
    KiCadPCBExporter().export(board, out)
    print(f"Generated: {out}")
    print(f"Components: {len(board.components)}")
    return 0
