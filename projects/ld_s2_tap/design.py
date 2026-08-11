from hdf import Board
from hdf.circuits import (
    add_composite_input_channel,
    add_non_inverting_amplifier,
)
from hdf.components import (
    header_1x03,
    make_test_point,
)
from hdf.net import Net


def build_board():
    board = Board(
        name="LD-S2 COMPOSITE TAP REV-A1 DEV",
        width=70,
        height=50,
        layers=2,
    )

    # --------------------------------------------------------------
    # Mounting holes
    # --------------------------------------------------------------

    for ref, x, y in [
        ("H1", 3, 3),
        ("H2", 67, 3),
        ("H3", 3, 47),
        ("H4", 67, 47),
    ]:
        board.add_mounting_hole(
            ref,
            x,
            y,
        )

    # --------------------------------------------------------------
    # Shared board nets
    # --------------------------------------------------------------

    selected_video = Net("SELECTED_VIDEO")
    amplifier_output = Net("AMPLIFIER_OUTPUT")

    plus_5v = Net("+5V")
    minus_5v = Net("-5V")
    agnd = Net("AGND")

    # --------------------------------------------------------------
    # Composite input 1
    # --------------------------------------------------------------

    channel1 = add_composite_input_channel(
        board,
        index=1,
        label="CN13-3",
        x=8,
        y=39,
        selected_net=selected_video,
    )

    # --------------------------------------------------------------
    # Composite input 2
    # --------------------------------------------------------------

    channel2 = add_composite_input_channel(
        board,
        index=2,
        label="R220-L203",
        x=8,
        y=28,
        selected_net=selected_video,
    )

    # --------------------------------------------------------------
    # Composite input 3
    # --------------------------------------------------------------

    channel3 = add_composite_input_channel(
        board,
        index=3,
        label="CN108-1",
        x=8,
        y=17,
        selected_net=selected_video,
    )

    # --------------------------------------------------------------
    # Input grounds
    # --------------------------------------------------------------

    agnd.connect(
        channel1.connector.pad(2)
    )

    agnd.connect(
        channel2.connector.pad(2)
    )

    agnd.connect(
        channel3.connector.pad(2)
    )

    # --------------------------------------------------------------
    # Selected-video test point
    # --------------------------------------------------------------

    tp1 = board.add(
        make_test_point(
            "TP1",
            "SELECTED_VIDEO",
            x=39,
            y=28,
        )
    )

    selected_video.connect(
        tp1.pad(1)
    )

    # --------------------------------------------------------------
    # AD8055 non-inverting gain-2 amplifier
    # --------------------------------------------------------------

    amplifier = add_non_inverting_amplifier(
        board,
        ref_index=1,
        x=50,
        y=28,
        input_net=selected_video,
        output_net=amplifier_output,
        positive_supply=plus_5v,
        negative_supply=minus_5v,
        ground=agnd,
        gain_resistance="499R",
        feedback_resistance="499R",
    )

    # --------------------------------------------------------------
    # Amplifier output test point
    # --------------------------------------------------------------

    tp2 = board.add(
        make_test_point(
            "TP2",
            "AMPLIFIER_OUTPUT",
            x=61,
            y=28,
        )
    )

    amplifier_output.connect(
        tp2.pad(1)
    )

    # --------------------------------------------------------------
    # Power connector
    #
    # J5:
    #   pin 1 = +5 V
    #   pin 2 = AGND
    #   pin 3 = -5 V
    # --------------------------------------------------------------

    j5 = board.add(
        header_1x03(
            "J5",
            "+5 / AGND / -5",
            x=8,
            y=8,
        )
    )

    plus_5v.connect(
        j5.pad(1)
    )

    agnd.connect(
        j5.pad(2)
    )

    minus_5v.connect(
        j5.pad(3)
    )

    # --------------------------------------------------------------
    # Add shared nets to the board
    #
    # The amplifier's private feedback net is added internally by
    # add_non_inverting_amplifier().
    # --------------------------------------------------------------

    board.add_net(
        selected_video
    )

    board.add_net(
        amplifier_output
    )

    board.add_net(
        plus_5v
    )

    board.add_net(
        minus_5v
    )

    board.add_net(
        agnd
    )

    return board