from hdf import Board
from hdf.circuits import add_non_inverting_amplifier
from hdf.net import Net


def build_amplifier():
    board = Board(
        "test",
        width=100,
        height=80,
    )

    input_net = Net(
        "INPUT"
    )

    output_net = Net(
        "OUTPUT"
    )

    plus = Net(
        "+5V"
    )

    minus = Net(
        "-5V"
    )

    ground = Net(
        "AGND"
    )

    amplifier = add_non_inverting_amplifier(
        board,
        ref_index=1,
        x=50,
        y=30,
        input_net=input_net,
        output_net=output_net,
        positive_supply=plus,
        negative_supply=minus,
        ground=ground,
    )

    return board, amplifier


def test_feedback_net_has_routed_copper():
    board, amplifier = build_amplifier()

    tracks = [
        track
        for track in board.tracks
        if track.net == amplifier.feedback_net.name
    ]

    assert len(tracks) == 3


def test_feedback_tracks_have_positive_length():
    board, amplifier = build_amplifier()

    tracks = [
        track
        for track in board.tracks
        if track.net == amplifier.feedback_net.name
    ]

    assert all(
        track.length > 0
        for track in tracks
    )


def test_feedback_tracks_start_from_real_pad_geometry():
    board, amplifier = build_amplifier()

    minus_input = amplifier.opamp.pin_position(
        "-IN"
    )

    assert any(
        track.start == minus_input
        or track.end == minus_input
        for track in board.tracks
    )