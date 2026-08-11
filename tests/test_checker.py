from hdf import Board
from hdf.checker import ConstraintChecker
from hdf.components import resistor_0805
from hdf.constraints import KeepClose, KeepShort


def test_keep_close_passes():
    board = Board(
        "test",
        width=70,
        height=50,
    )

    board.add(
        resistor_0805(
            "R1",
            "1k",
            x=10,
            y=10,
        )
    )

    board.add(
        resistor_0805(
            "R2",
            "1k",
            x=11,
            y=10,
        )
    )

    board.add_constraint(
        KeepClose(
            component="R2",
            target="R1:1",
            max_distance_mm=2.0,
        )
    )

    report = ConstraintChecker().check(
        board
    )

    assert report.passed == 1
    assert report.failed == 0


def test_keep_close_fails():
    board = Board(
        "test",
        width=70,
        height=50,
    )

    board.add(
        resistor_0805(
            "R1",
            "1k",
            x=10,
            y=10,
        )
    )

    board.add(
        resistor_0805(
            "R2",
            "1k",
            x=20,
            y=10,
        )
    )

    board.add_constraint(
        KeepClose(
            component="R2",
            target="R1:1",
            max_distance_mm=2.0,
        )
    )

    report = ConstraintChecker().check(
        board
    )

    assert report.passed == 0
    assert report.failed == 1


def test_keep_short_is_deferred():
    board = Board(
        "test",
        width=70,
        height=50,
    )

    board.add_constraint(
        KeepShort(
            net="VIDEO",
            max_length_mm=5.0,
        )
    )

    report = ConstraintChecker().check(
        board
    )

    assert report.deferred == 1
    assert report.failed == 0