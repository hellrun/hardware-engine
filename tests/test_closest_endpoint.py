from hdf import Board
from hdf.components import (
    header_1x02,
    resistor_0805,
)
from hdf.geometry import Position
from hdf.net import Net


def test_closest_endpoint_returns_nearest_pad():
    board = Board(
        "test",
        width=100,
        height=60,
    )

    j1 = board.add(
        header_1x02(
            "J1",
            "POWER",
            x=10,
            y=10,
        )
    )

    j2 = board.add(
        header_1x02(
            "J2",
            "LOCAL",
            x=40,
            y=30,
        )
    )

    r1 = board.add(
        resistor_0805(
            "R1",
            "1k",
            x=50,
            y=30,
        )
    )

    supply = Net(
        "+5V"
    )

    supply.connect(
        j1.pad(1)
    )

    supply.connect(
        j2.pad(1)
    )

    supply.connect(
        r1.pad(1)
    )

    board.add_net(
        supply
    )

    endpoint = board.closest_endpoint(
        supply,
        Position(45, 30),
        exclude=(
            r1.pad(1),
        ),
    )

    assert endpoint == j2.pad(1)


def test_closest_endpoint_can_use_net_name():
    board = Board(
        "test",
        width=100,
        height=60,
    )

    j1 = board.add(
        header_1x02(
            "J1",
            "A",
            x=10,
            y=10,
        )
    )

    j2 = board.add(
        header_1x02(
            "J2",
            "B",
            x=30,
            y=10,
        )
    )

    supply = Net(
        "+5V"
    )

    supply.connect(
        j1.pad(1)
    )

    supply.connect(
        j2.pad(1)
    )

    board.add_net(
        supply
    )

    endpoint = board.closest_endpoint(
        "+5V",
        Position(29, 10),
    )

    assert endpoint == j2.pad(1)


def test_closest_endpoint_respects_exclusions():
    board = Board(
        "test",
        width=100,
        height=60,
    )

    j1 = board.add(
        header_1x02(
            "J1",
            "A",
            x=10,
            y=10,
        )
    )

    j2 = board.add(
        header_1x02(
            "J2",
            "B",
            x=30,
            y=10,
        )
    )

    supply = Net(
        "+5V"
    )

    supply.connect(
        j1.pad(1)
    )

    supply.connect(
        j2.pad(1)
    )

    board.add_net(
        supply
    )

    endpoint = board.closest_endpoint(
        supply,
        Position(29, 10),
        exclude=(
            j2.pad(1),
        ),
    )

    assert endpoint == j1.pad(1)