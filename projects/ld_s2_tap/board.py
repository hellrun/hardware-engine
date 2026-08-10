from hdf import Board
from hdf.components import (
    resistor_0805,
    capacitor_0805,
    header_1x02,
    header_1x03,
    make_test_point,
    solder_jumper,
)
from hdf.net import Net


def build_board():
    board = Board(
        name="LD-S2 COMPOSITE TAP REV-A1 DEV",
        width=70,
        height=50,
        layers=2,
    )

    # Mounting holes
    for ref, x, y in [
        ("H1", 3, 3),
        ("H2", 67, 3),
        ("H3", 3, 47),
        ("H4", 67, 47),
    ]:
        board.add_mounting_hole(ref, x, y)

    # ------------------------------------------------------------------
    # Composite input calibration row
    # ------------------------------------------------------------------

    j1 = board.add(
        header_1x02(
            "J1",
            "CN13-3",
            x=8,
            y=39,
        )
    )

    r1 = board.add(
        resistor_0805(
            "R1",
            "49.9R",
            x=16,
            y=39,
        )
    )

    c1 = board.add(
        capacitor_0805(
            "C1",
            "1uF",
            x=24,
            y=39,
        )
    )

    sj1 = board.add(
        solder_jumper(
            "SJ1",
            "DC BYPASS",
            x=24,
            y=35,
        )
    )

    jp1 = board.add(
        header_1x02(
            "JP1",
            "SELECT",
            x=32,
            y=39,
        )
    )

    tp1 = board.add(
        make_test_point(
            "TP1",
            "VIN",
            x=40,
            y=39,
        )
    )

    # ------------------------------------------------------------------
    # Power connector
    # Nets for this will be added later.
    # ------------------------------------------------------------------

    board.add(
        header_1x03(
            "J5",
            "+5 / AGND / -5",
            x=8,
            y=8,
        )
    )

    # ------------------------------------------------------------------
    # Electrical nets
    # ------------------------------------------------------------------

    video_in = Net("VIDEO_IN")
    video_in.connect(j1.pad(1))
    video_in.connect(r1.pad(1))
    board.add_net(video_in)

    after_r1 = Net("AFTER_R1")
    after_r1.connect(r1.pad(2))
    after_r1.connect(c1.pad(1))
    after_r1.connect(sj1.pad(1))
    board.add_net(after_r1)

    coupled_video = Net("COUPLED_VIDEO")
    coupled_video.connect(c1.pad(2))
    coupled_video.connect(sj1.pad(2))
    coupled_video.connect(jp1.pad(1))
    board.add_net(coupled_video)

    selected_video = Net("SELECTED_VIDEO")
    selected_video.connect(jp1.pad(2))
    selected_video.connect(tp1.pad(1))
    board.add_net(selected_video)

    return board