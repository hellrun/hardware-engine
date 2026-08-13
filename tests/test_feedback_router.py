from hdf import Board
from hdf.components import (
    ad8055_soic8,
    resistor_0805,
)
from hdf.net import Net
from hdf.routers import FeedbackRouter


def test_feedback_router_creates_three_tracks():
    board = Board(
        "test",
        width=100,
        height=80,
    )

    u1 = board.add(
        ad8055_soic8(
            "U1",
            x=50,
            y=30,
        )
    )

    r6 = board.add(
        resistor_0805(
            "R6",
            "499R",
            x=45,
            y=34,
            rotation=90,
        )
    )

    r7 = board.add(
        resistor_0805(
            "R7",
            "499R",
            x=48,
            y=30,
            rotation=90,
        )
    )

    feedback = Net(
        "U1_FEEDBACK"
    )

    feedback.connect(
        u1.pin("-IN")
    )

    feedback.connect(
        r6.pad(1)
    )

    feedback.connect(
        r7.pad(1)
    )

    board.add_net(
        feedback
    )

    tracks = FeedbackRouter().route(
        board,
        opamp=u1,
        feedback_resistor=r7,
        gain_resistor=r6,
        net=feedback,
    )

    assert len(tracks) == 3
    assert len(board.tracks) == 3


def test_feedback_router_uses_real_minus_input_position():
    board = Board(
        "test",
        width=100,
        height=80,
    )

    u1 = board.add(
        ad8055_soic8(
            "U1",
            x=50,
            y=30,
        )
    )

    r6 = board.add(
        resistor_0805(
            "R6",
            "499R",
            x=45,
            y=34,
            rotation=90,
        )
    )

    r7 = board.add(
        resistor_0805(
            "R7",
            "499R",
            x=48,
            y=30,
            rotation=90,
        )
    )

    feedback = Net(
        "U1_FEEDBACK"
    )

    feedback.connect(
        u1.pin("-IN")
    )

    feedback.connect(
        r6.pad(1)
    )

    feedback.connect(
        r7.pad(1)
    )

    board.add_net(
        feedback
    )

    FeedbackRouter().route(
        board,
        opamp=u1,
        feedback_resistor=r7,
        gain_resistor=r6,
        net=feedback,
    )

    minus_input = u1.pin_position(
        "-IN"
    )

    assert any(
        track.start == minus_input
        or track.end == minus_input
        for track in board.tracks
    )