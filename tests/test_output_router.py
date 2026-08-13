from hdf import Board
from hdf.components import (
    ad8055_soic8,
    header_1x02,
    make_test_point,
    resistor_0805,
)
from hdf.net import Net
from hdf.routers import OutputRouter


def build_output_stage():
    board = Board(
        "test",
        width=100,
        height=60,
    )

    amp_out = Net(
        "AMPLIFIER_OUTPUT"
    )

    video_out = Net(
        "VIDEO_OUT"
    )

    board.add_net(
        amp_out
    )

    board.add_net(
        video_out
    )

    u1 = board.add(
        ad8055_soic8(
            "U1",
            x=30,
            y=30,
        )
    )

    tp2 = board.add(
        make_test_point(
            "TP2",
            "AMP_OUT",
            x=40,
            y=30,
        )
    )

    r8 = board.add(
        resistor_0805(
            "R8",
            "75R",
            x=50,
            y=30,
        )
    )

    tp3 = board.add(
        make_test_point(
            "TP3",
            "VIDEO_OUT",
            x=60,
            y=30,
        )
    )

    j6 = board.add(
        header_1x02(
            "J6",
            "VIDEO OUT",
            x=70,
            y=30,
        )
    )

    return (
        board,
        u1,
        tp2,
        r8,
        tp3,
        j6,
        amp_out,
        video_out,
    )


def test_output_router_creates_four_tracks():
    (
        board,
        u1,
        tp2,
        r8,
        tp3,
        j6,
        amp_out,
        video_out,
    ) = build_output_stage()

    tracks = OutputRouter().route(
        board,
        opamp=u1,
        pre_testpoint=tp2,
        series_resistor=r8,
        output_testpoint=tp3,
        connector=j6,
        amplifier_output_net=amp_out,
        video_output_net=video_out,
    )

    assert len(tracks) == 4
    assert len(board.tracks) == 4


def test_output_router_uses_correct_nets():
    (
        board,
        u1,
        tp2,
        r8,
        tp3,
        j6,
        amp_out,
        video_out,
    ) = build_output_stage()

    tracks = OutputRouter().route(
        board,
        opamp=u1,
        pre_testpoint=tp2,
        series_resistor=r8,
        output_testpoint=tp3,
        connector=j6,
        amplifier_output_net=amp_out,
        video_output_net=video_out,
    )

    assert tracks[0].net == "AMPLIFIER_OUTPUT"
    assert tracks[1].net == "AMPLIFIER_OUTPUT"

    assert tracks[2].net == "VIDEO_OUT"
    assert tracks[3].net == "VIDEO_OUT"


def test_output_router_uses_real_opamp_output_pad():
    (
        board,
        u1,
        tp2,
        r8,
        tp3,
        j6,
        amp_out,
        video_out,
    ) = build_output_stage()

    tracks = OutputRouter().route(
        board,
        opamp=u1,
        pre_testpoint=tp2,
        series_resistor=r8,
        output_testpoint=tp3,
        connector=j6,
        amplifier_output_net=amp_out,
        video_output_net=video_out,
    )

    output_position = u1.pin_position(
        "OUT"
    )

    assert tracks[0].start == output_position