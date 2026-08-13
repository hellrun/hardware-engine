from hdf import Board
from hdf.circuits import (
    add_75ohm_video_output,
    add_non_inverting_amplifier,
)
from hdf.net import Net


def build_test_amplifier(board):
    input_net = Net(
        "INPUT"
    )

    amp_out = Net(
        "AMPLIFIER_OUTPUT"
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

    # --------------------------------------------------------------
    # Shared nets must be registered before circuit routing occurs.
    #
    # Circuit builders populate these Net objects with endpoints,
    # while routing policies require the nets to already exist on
    # the Board.
    # --------------------------------------------------------------

    board.add_net(
        input_net
    )

    board.add_net(
        amp_out
    )

    board.add_net(
        plus
    )

    board.add_net(
        minus
    )

    board.add_net(
        ground
    )

    amplifier = add_non_inverting_amplifier(
        board,
        ref_index=1,
        x=20,
        y=20,
        input_net=input_net,
        output_net=amp_out,
        positive_supply=plus,
        negative_supply=minus,
        ground=ground,
    )

    return amplifier, amp_out, ground


def test_75ohm_video_output_components():
    board = Board(
        "test",
        width=100,
        height=50,
    )

    amplifier, amp_out, ground = build_test_amplifier(
        board
    )

    output = add_75ohm_video_output(
        board,
        amplifier=amplifier,
        amplifier_output_net=amp_out,
        ground=ground,
    )

    assert output.series_resistor.ref == "R8"
    assert output.series_resistor.value == "75R"

    assert (
        output.pre_termination_testpoint.ref
        == "TP2"
    )

    assert (
        output.output_testpoint.ref
        == "TP3"
    )

    assert output.connector.ref == "J6"


def test_75ohm_video_output_connections():
    board = Board(
        "test",
        width=100,
        height=50,
    )

    amplifier, amp_out, ground = build_test_amplifier(
        board
    )

    output = add_75ohm_video_output(
        board,
        amplifier=amplifier,
        amplifier_output_net=amp_out,
        ground=ground,
    )

    assert (
        output.series_resistor.pad(1)
        in amp_out.endpoints
    )

    assert (
        output.series_resistor.pad(2)
        in output.output_net.endpoints
    )

    assert (
        output.connector.pad(1)
        in output.output_net.endpoints
    )

    assert (
        output.connector.pad(2)
        in ground.endpoints
    )

    assert (
        output.output_net.name
        == "VIDEO_OUT"
    )


def test_75ohm_video_output_is_routed():
    board = Board(
        "test",
        width=100,
        height=50,
    )

    amplifier, amp_out, ground = build_test_amplifier(
        board
    )

    output = add_75ohm_video_output(
        board,
        amplifier=amplifier,
        amplifier_output_net=amp_out,
        ground=ground,
    )

    amp_tracks = [
        track
        for track in board.tracks
        if track.net == "AMPLIFIER_OUTPUT"
    ]

    video_tracks = [
        track
        for track in board.tracks
        if track.net == "VIDEO_OUT"
    ]

    assert len(amp_tracks) == 2
    assert len(video_tracks) == 2

    assert all(
        track.length > 0
        for track in amp_tracks
        + video_tracks
    )

    assert output.output_net.name == "VIDEO_OUT"