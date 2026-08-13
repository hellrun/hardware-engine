from __future__ import annotations

import importlib.util
import sys
from pathlib import Path


def load_board(path):
    path = Path(path).resolve()

    if not path.exists():
        raise FileNotFoundError(
            f"Project file not found: {path}"
        )

    project_directory = path.parent

    spec = importlib.util.spec_from_file_location(
        "hardware_engine_project",
        path,
    )

    if spec is None or spec.loader is None:
        raise ImportError(
            f"Unable to load project: {path}"
        )

    module = importlib.util.module_from_spec(
        spec
    )

    # Allow project files to import sibling modules, e.g.
    #
    #   projects/ld_s2_tap/
    #       design.py
    #       layout.py
    #
    # so design.py can simply use:
    #
    #   from layout import LDS2RevALayout
    #
    project_directory_text = str(
        project_directory
    )

    added_to_path = False

    if project_directory_text not in sys.path:
        sys.path.insert(
            0,
            project_directory_text,
        )

        added_to_path = True

    try:
        spec.loader.exec_module(
            module
        )

        if not hasattr(
            module,
            "build_board",
        ):
            raise AttributeError(
                f"{path} does not define build_board()"
            )

        board = module.build_board()

    finally:
        if added_to_path:
            try:
                sys.path.remove(
                    project_directory_text
                )
            except ValueError:
                pass

    return board