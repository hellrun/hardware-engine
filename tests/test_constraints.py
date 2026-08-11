from hdf import Board
from hdf.constraints import KeepClose, KeepShort


def test_board_stores_keep_close_constraint():
    board = Board(
        "test",
        width=70,
        height=50,
    )

    constraint = KeepClose(
        component="R7",
        target="U1:-IN",
        max_distance_mm=2.0,
    )

    board.add_constraint(constraint)

    assert len(board.constraints) == 1
    assert board.constraints[0] == constraint


def test_board_stores_keep_short_constraint():
    board = Board(
        "test",
        width=70,
        height=50,
    )

    constraint = KeepShort(
        net="U1_FEEDBACK",
        max_length_mm=5.0,
    )

    board.add_constraint(constraint)

    assert len(board.constraints) == 1
    assert board.constraints[0].net == "U1_FEEDBACK"