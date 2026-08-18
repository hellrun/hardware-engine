from hdf import Board
from hdf.circuits import (
    add_75ohm_video_output,
    add_composite_input_channel,
    add_non_inverting_amplifier,
)
from hdf.components import (
    capacitor_0805,
    header_1x03,
    make_test_point,
)
from hdf.net import Net

from layout import LDS2RevALayout


def build_board():
    layout = LDS2RevALayout()

    board = Board(
        name="LD-S2 COMPOSITE TAP REV-A1 DEV",
        width=70,
        height=50,
        layers=2,
    )

    # --------------------------------------------------------------
    # Mechanical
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
    # Shared electrical nets
    # --------------------------------------------------------------

    selected_video = Net(
        "SELECTED_VIDEO"
    )

    amplifier_output = Net(
        "AMPLIFIER_OUTPUT"
    )

    plus_5v = Net(
        "+5V"
    )

    minus_5v = Net(
        "-5V"
    )

    agnd = Net(
        "AGND"
    )

    # --------------------------------------------------------------
    # Register shared nets early.
    #
    # Circuit builders retain references to these Net objects and
    # populate their endpoints later. Registering them now allows
    # routing policies to generate copper during circuit construction.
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

    # --------------------------------------------------------------
    # Input channel 1
    #
    # CN13 pin 3
    # --------------------------------------------------------------

    p = layout.input_1

    channel1 = add_composite_input_channel(
        board,
        index=1,
        label="CN13-3",
        x=p.x,
        y=p.y,
        selected_net=selected_video,
    )

    # --------------------------------------------------------------
    # Input channel 2
    #
    # R220 / L203 junction
    # --------------------------------------------------------------

    p = layout.input_2

    channel2 = add_composite_input_channel(
        board,
        index=2,
        label="R220-L203",
        x=p.x,
        y=p.y,
        selected_net=selected_video,
    )

    # --------------------------------------------------------------
    # Input channel 3
    #
    # CN108 pin 1
    # --------------------------------------------------------------

    p = layout.input_3

    channel3 = add_composite_input_channel(
        board,
        index=3,
        label="CN108-1",
        x=p.x,
        y=p.y,
        selected_net=selected_video,
    )

    # --------------------------------------------------------------
    # Input returns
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
    # Selected-video measurement
    # --------------------------------------------------------------

    p = layout.selected_video

    tp1 = board.add(
        make_test_point(
            "TP1",
            "SELECTED_VIDEO",
            x=p.x,
            y=p.y,
        )
    )

    selected_video.connect(
        tp1.pad(1)
    )

    # --------------------------------------------------------------
    # High-speed video amplifier
    # --------------------------------------------------------------

    p = layout.amplifier

    amplifier = add_non_inverting_amplifier(
        board,
        ref_index=1,
        x=p.x,
        y=p.y,
        input_net=selected_video,
        output_net=amplifier_output,
        positive_supply=plus_5v,
        negative_supply=minus_5v,
        ground=agnd,
        gain_resistance="499R",
        feedback_resistance="499R",
    )

    # --------------------------------------------------------------
    # 75-ohm output stage
    #
    # Placement is derived from the amplifier by the output circuit.
    # --------------------------------------------------------------

    add_75ohm_video_output(
        board,
        amplifier=amplifier,
        amplifier_output_net=amplifier_output,
        ground=agnd,
    )

    # --------------------------------------------------------------
    # Power entry
    # --------------------------------------------------------------

    p = layout.power_connector

    j5 = board.add(
        header_1x03(
            "J5",
            "+5 / AGND / -5",
            x=p.x,
            y=p.y,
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
    # Local bulk supply capacitance
    #
    # 0805 remains a development footprint.
    # Actual parts will be selected before manufacturing freeze.
    # --------------------------------------------------------------

    p = layout.positive_bulk

    c6 = board.add(
        capacitor_0805(
            "C6",
            "10uF",
            x=p.x,
            y=p.y,
        )
    )

    plus_5v.connect(
        c6.pad(1)
    )

    agnd.connect(
        c6.pad(2)
    )

    p = layout.negative_bulk

    c7 = board.add(
        capacitor_0805(
            "C7",
            "10uF",
            x=p.x,
            y=p.y,
        )
    )

    minus_5v.connect(
        c7.pad(1)
    )

    agnd.connect(
        c7.pad(2)
    )

    from hdf.routers import PowerRouter

    PowerRouter().route(
        board,
        opamp=amplifier.opamp,
        positive_cap=amplifier.positive_decoupler,
        negative_cap=amplifier.negative_decoupler,
        positive_connector=j5.pad(1),
        negative_connector=j5.pad(3),
    )

    return board