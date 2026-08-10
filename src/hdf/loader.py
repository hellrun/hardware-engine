import importlib.util
from pathlib import Path
from hdf.board import Board

def load_board(path):
    path = Path(path).resolve()
    spec = importlib.util.spec_from_file_location("hdf_project_board", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    board = module.build_board()
    if not isinstance(board, Board):
        raise TypeError("build_board() must return Board")
    return board
