import argparse
from pathlib import Path

from hdf.checker import ConstraintChecker
from hdf.exporters import KiCadPCBExporter
from hdf.loader import load_board


def build_project(project):
    board = load_board(project)

    output = (
        Path("output")
        / f"{project.parent.name}_rev_a1.kicad_pcb"
    )

    KiCadPCBExporter().export(
        board,
        output,
    )

    print(
        f"Generated: {output}"
    )

    print(
        f"Components: {len(board.components)}"
    )

    print(
        f"Nets: {len(board.nets)}"
    )

    print(
        f"Constraints: {len(board.constraints)}"
    )

    return 0


def check_project(project):
    board = load_board(project)

    checker = ConstraintChecker()

    report = checker.check(
        board
    )

    print()
    print("Hardware Engine Constraint Report")
    print("=" * 33)
    print()

    if not report.results:
        print("No constraints defined.")
        return 0

    for result in report.results:
        print(
            f"[{result.status}] "
            f"{result.message}"
        )

    print()
    print(
        f"Passed:   {report.passed}"
    )

    print(
        f"Failed:   {report.failed}"
    )

    print(
        f"Deferred: {report.deferred}"
    )

    print()

    if report.ok:
        print("Result: PASS")
        return 0

    print("Result: FAIL")
    return 1


def main():
    parser = argparse.ArgumentParser(
        prog="hardware-engine"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True,
    )

    build_parser = subparsers.add_parser(
        "build",
        help="Generate PCB outputs",
    )

    build_parser.add_argument(
        "project",
        type=Path,
    )

    check_parser = subparsers.add_parser(
        "check",
        help="Evaluate design constraints",
    )

    check_parser.add_argument(
        "project",
        type=Path,
    )

    args = parser.parse_args()

    if args.command == "build":
        return build_project(
            args.project
        )

    if args.command == "check":
        return check_project(
            args.project
        )

    return 1


if __name__ == "__main__":
    raise SystemExit(main())