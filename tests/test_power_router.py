from hdf import Board
from hdf.components import (
    ad8055_soic8,
    capacitor_0805,
    header_1x03,
)
from hdf.net import Net
from hdf.routers import PowerRouter


def build_power_stage():
    board = Board(
        "test",
        width=100,
        height=60,
    )

    plus = Net("+5V")
    minus = Net("-5V")

    j5 = board.add(
        header_1x03(
            "J5",
            "+5 / AGND / -5",
            x=10,
            y=10,
        )
    )

    u1 = board.add(
        ad8055_soic8(
            "U1",
            x=50,
            y=30,
        )
    )

    c4 = board.add(
        capacitor_0805(
            "C4",
            "100nF",
            x=46,
            y=24,
        )
    )

    c5 = board.add(
        capacitor_0805(
            "C5",
            "100nF",
            x=46,
            y=36,
        )
    )

    plus.connect(
        j5.pad(1)
    )

    plus.connect(
        c4.pad(1)
    )

    plus.connect(
        u1.pin("+VS")
    )

    minus.connect(
        j5.pad(3)
    )

    minus.connect(
        c5.pad(1)
    )

    minus.connect(
        u1.pin("-VS")
    )

    board.add_net(
        plus
    )

    board.add_net(
        minus
    )

    return board, u1, c4, c5, j5


def route_power_stage():
    board, u1, c4, c5, j5 = build_power_stage()

    paths = PowerRouter().route(
        board,
        opamp=u1,
        positive_cap=c4,
        negative_cap=c5,
        positive_connector=j5.pad(1),
        negative_connector=j5.pad(3),
    )

    return (
        board,
        u1,
        c4,
        c5,
        j5,
        paths,
    )


def test_power_router_creates_four_paths():
    (
        board,
        u1,
        c4,
        c5,
        j5,
        paths,
    ) = route_power_stage()

    assert len(paths) == 4


def test_power_router_expands_paths_into_tracks():
    (
        board,
        u1,
        c4,
        c5,
        j5,
        paths,
    ) = route_power_stage()

    expected_track_count = sum(
        len(path.segments)
        for path in paths
    )

    assert len(board.tracks) == expected_track_count

    assert expected_track_count == 8


def test_power_router_uses_correct_supply_nets():
    (
        board,
        u1,
        c4,
        c5,
        j5,
        paths,
    ) = route_power_stage()

    assert paths[0].net == "+5V"
    assert paths[1].net == "+5V"

    assert paths[2].net == "-5V"
    assert paths[3].net == "-5V"


def test_power_router_reaches_real_supply_pins():
    (
        board,
        u1,
        c4,
        c5,
        j5,
        paths,
    ) = route_power_stage()

    plus_pin = u1.pin_position(
        "+VS"
    )

    minus_pin = u1.pin_position(
        "-VS"
    )

    all_points = [
        point
        for path in paths
        for point in path.points
    ]

    assert plus_pin in all_points
    assert minus_pin in all_points


def test_power_router_reaches_decouplers():
    (
        board,
        u1,
        c4,
        c5,
        j5,
        paths,
    ) = route_power_stage()

    plus_cap = c4.pad_position(
        "1"
    )

    minus_cap = c5.pad_position(
        "1"
    )

    all_points = [
        point
        for path in paths
        for point in path.points
    ]

    assert plus_cap in all_points
    assert minus_cap in all_points


def test_power_router_tracks_have_positive_length():
    (
        board,
        u1,
        c4,
        c5,
        j5,
        paths,
    ) = route_power_stage()

    assert all(
        track.length > 0
        for track in board.tracks
    )