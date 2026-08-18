import pytest

from hdf import Board
from hdf.geometry import Position
from hdf.net import Net
from hdf.routing import (
    Path,
    manhattan_path,
)


def test_path_expands_into_segments():
    path = Path(
        net="VIDEO",
        points=(
            Position(10, 10),
            Position(20, 10),
            Position(20, 20),
        ),
        width=0.4,
    )

    assert len(path.segments) == 2


def test_path_length():
    path = Path(
        net="VIDEO",
        points=(
            Position(10, 10),
            Position(20, 10),
            Position(20, 15),
        ),
    )

    assert path.length == pytest.approx(
        15.0
    )


def test_manhattan_horizontal_first():
    path = manhattan_path(
        net="VIDEO",
        start=Position(10, 10),
        end=Position(30, 25),
        prefer="horizontal",
    )

    assert path.points == (
        Position(10, 10),
        Position(30, 10),
        Position(30, 25),
    )


def test_manhattan_vertical_first():
    path = manhattan_path(
        net="VIDEO",
        start=Position(10, 10),
        end=Position(30, 25),
        prefer="vertical",
    )

    assert path.points == (
        Position(10, 10),
        Position(10, 25),
        Position(30, 25),
    )


def test_straight_manhattan_path_has_one_segment():
    path = manhattan_path(
        net="VIDEO",
        start=Position(10, 10),
        end=Position(30, 10),
    )

    assert len(path.segments) == 1


def test_board_add_path_adds_segments():
    board = Board(
        "test",
        width=50,
        height=50,
    )

    board.add_net(
        Net("VIDEO")
    )

    path = manhattan_path(
        net="VIDEO",
        start=Position(10, 10),
        end=Position(30, 20),
    )

    board.add_path(
        path
    )

    assert len(board.tracks) == 2