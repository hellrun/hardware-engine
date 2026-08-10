from __future__ import annotations
import importlib.util
from pathlib import Path
from hdf.board import Board

def load_board(path: Path) -> Board:
    path = Path(path).resolve()
    spec = importlib.util.spec_from_file_location("hdf_project_board", path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Unable to load project file: {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if not hasattr(module, "build_board"):
        raise AttributeError(f"{path} must define build_board()")
    board = module.build_board()
    if not isinstance(board, Board):
        raise TypeError("build_board() did not return hdf.Board")
    return board
