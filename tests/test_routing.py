import pytest

from hdf import Board
from hdf.geometry import Position
from hdf.net import Net
from hdf.routing import Track


def test_track_length():
    track = Track(
        net="VIDEO",
        start=Position(10, 10),
        end=Position(13, 14),
        width=0.25,
    )

    assert track.length == pytest.approx(
        5.0
    )


def test_board_accepts_track_for_known_net():
    board = Board(
        "test",
        width=50,
        height=50,
    )

    board.add_net(
        Net("VIDEO")
    )

    track = board.add_track(
        Track(
            net="VIDEO",
            start=Position(10, 10),
            end=Position(20, 10),
        )
    )

    assert track in board.tracks


def test_board_rejects_track_for_unknown_net():
    board = Board(
        "test",
        width=50,
        height=50,
    )

    with pytest.raises(ValueError):
        board.add_track(
            Track(
                net="UNKNOWN",
                start=Position(10, 10),
                end=Position(20, 10),
            )
        )