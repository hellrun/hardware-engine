import pytest

from hdf import Board
from hdf.components import (
    ad8055_soic8,
    resistor_0805,
)
from hdf.net import Net


def test_net_for_numbered_pad():
    board = Board(
        "test",
        width=50,
        height=50,
    )

    r1 = board.add(
        resistor_0805(
            "R1",
            "1k",
            x=10,
            y=10,
        )
    )

    video = Net(
        "VIDEO"
    )

    video.connect(
        r1.pad(1)
    )

    board.add_net(
        video
    )

    assert board.net_for(
        r1.pad(1)
    ) is video


def test_net_for_named_pin():
    board = Board(
        "test",
        width=50,
        height=50,
    )

    u1 = board.add(
        ad8055_soic8(
            "U1",
            x=20,
            y=20,
        )
    )

    output = Net(
        "OUTPUT"
    )

    output.connect(
        u1.pin("OUT")
    )

    board.add_net(
        output
    )

    assert board.net_for(
        u1.pin("OUT")
    ) is output


def test_net_for_unconnected_endpoint_raises():
    board = Board(
        "test",
        width=50,
        height=50,
    )

    r1 = board.add(
        resistor_0805(
            "R1",
            "1k",
            x=10,
            y=10,
        )
    )

    with pytest.raises(
        ValueError,
        match="No net connected",
    ):
        board.net_for(
            r1.pad(1)
        )


def test_endpoints_for_net_object():
    board = Board(
        "test",
        width=50,
        height=50,
    )

    r1 = board.add(
        resistor_0805(
            "R1",
            "1k",
            x=10,
            y=10,
        )
    )

    r2 = board.add(
        resistor_0805(
            "R2",
            "1k",
            x=20,
            y=10,
        )
    )

    video = Net(
        "VIDEO"
    )

    video.connect(
        r1.pad(1)
    )

    video.connect(
        r2.pad(2)
    )

    board.add_net(
        video
    )

    endpoints = board.endpoints_for(
        video
    )

    assert r1.pad(1) in endpoints
    assert r2.pad(2) in endpoints
    assert len(endpoints) == 2


def test_endpoints_for_net_name():
    board = Board(
        "test",
        width=50,
        height=50,
    )

    r1 = board.add(
        resistor_0805(
            "R1",
            "1k",
            x=10,
            y=10,
        )
    )

    video = Net(
        "VIDEO"
    )

    video.connect(
        r1.pad(1)
    )

    board.add_net(
        video
    )

    endpoints = board.endpoints_for(
        "VIDEO"
    )

    assert endpoints == (
        r1.pad(1),
    )


def test_endpoints_for_unknown_net_raises():
    board = Board(
        "test",
        width=50,
        height=50,
    )

    with pytest.raises(
        ValueError,
        match="Unknown net",
    ):
        board.endpoints_for(
            "DOES_NOT_EXIST"
        )