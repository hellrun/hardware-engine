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
    # --------------------------------------------------------------

    selected_video = Net("SELECTED_VIDEO")

    # --------------------------------------------------------------
    # Composite input channel 1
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
    # Selected-video test point
    # --------------------------------------------------------------

    tp1 = board.add(
        make_test_point(
            "TP1",
            "VIN",
            x=40,
            y=39,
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
    # Electrical power nets will be added later.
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