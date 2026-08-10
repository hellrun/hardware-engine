from hdf import Board
from hdf.blocks import add_composite_input_channel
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
    # Shared selected-video net
    #
    # JP1.2 / JP2.2 / JP3.2 all connect here.
    # Only one selector jumper will be fitted at a time.
    # --------------------------------------------------------------

    selected_video = Net("SELECTED_VIDEO")

    # --------------------------------------------------------------
    # Input 1
    # LD-S2 candidate tap:
    # CN13 pin 3
    # --------------------------------------------------------------

    add_composite_input_channel(
        board,
        index=1,
        label="CN13-3",
        x=8,
        y=39,
        selected_net=selected_video,
    )

    # --------------------------------------------------------------
    # Input 2
    # LD-S2 candidate tap:
    # R220 / L203 junction
    # --------------------------------------------------------------

    add_composite_input_channel(
        board,
        index=2,
        label="R220-L203",
        x=8,
        y=28,
        selected_net=selected_video,
    )

    # --------------------------------------------------------------
    # Input 3
    # LD-S2 candidate tap:
    # CN108 pin 1
    # --------------------------------------------------------------

    add_composite_input_channel(
        board,
        index=3,
        label="CN108-1",
        x=8,
        y=17,
        selected_net=selected_video,
    )

    # --------------------------------------------------------------
    # Selected-video test point
    # --------------------------------------------------------------

    tp1 = board.add(
        make_test_point(
            "TP1",
            "SELECTED_VIDEO",
            x=40,
            y=28,
        )
    )

    selected_video.connect(
        tp1.pad(1)
    )

    board.add_net(
        selected_video
    )

    # --------------------------------------------------------------
    # Power connector
    #
    # Pin 1 = +5 V
    # Pin 2 = AGND
    # Pin 3 = -5 V
    #
    # Nets will be implemented in the power-stage milestone.
    # --------------------------------------------------------------

    board.add(
        header_1x03(
            "J5",
            "+5 / AGND / -5",
            x=8,
            y=8,
        )
    )

    return board