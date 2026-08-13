from dataclasses import dataclass

from hdf import Placement
from hdf.components import (
    resistor_0805,
    capacitor_0805,
    header_1x02,
    make_test_point,
    solder_jumper,
)
from hdf.layouts import HighSpeedOpAmpLayout
from hdf.net import Net
from hdf.constraints import KeepShort
from hdf.routers import OutputRouter


@dataclass(frozen=True)
class CompositeInputChannel:
    connector: object
    resistor: object
    capacitor: object
    bypass_jumper: object
    selector: object


@dataclass(frozen=True)
class VideoOutput75Ohm:
    series_resistor: object
    pre_termination_testpoint: object
    output_testpoint: object
    connector: object
    output_net: Net


def add_composite_input_channel(
    board,
    *,
    index: int,
    label: str,
    x: float,
    y: float,
    selected_net: Net,
) -> CompositeInputChannel:

    connector = board.add(
        header_1x02(
            f"J{index}",
            label,
            x=x,
            y=y,
        )
    )

    resistor_position = Placement.right_of(
        connector,
        8,
    )

    resistor = board.add(
        resistor_0805(
            f"R{index}",
            "49.9R",
            x=resistor_position.x,
            y=resistor_position.y,
        )
    )

    capacitor_position = Placement.right_of(
        resistor,
        8,
    )

    capacitor = board.add(
        capacitor_0805(
            f"C{index}",
            "1uF",
            x=capacitor_position.x,
            y=capacitor_position.y,
        )
    )

    jumper_position = Placement.above(
        capacitor,
        4,
    )

    bypass_jumper = board.add(
        solder_jumper(
            f"SJ{index}",
            "DC BYPASS",
            x=jumper_position.x,
            y=jumper_position.y,
        )
    )

    selector_position = Placement.right_of(
        capacitor,
        8,
    )

    selector = board.add(
        header_1x02(
            f"JP{index}",
            "SELECT",
            x=selector_position.x,
            y=selector_position.y,
        )
    )

    video_in = Net(
        f"INPUT{index}_VIDEO_IN"
    )

    video_in.connect(
        connector.pad(1)
    )

    video_in.connect(
        resistor.pad(1)
    )

    board.add_net(
        video_in
    )

    after_r = Net(
        f"INPUT{index}_AFTER_R"
    )

    after_r.connect(
        resistor.pad(2)
    )

    after_r.connect(
        capacitor.pad(1)
    )

    after_r.connect(
        bypass_jumper.pad(1)
    )

    board.add_net(
        after_r
    )

    coupled_video = Net(
        f"INPUT{index}_COUPLED_VIDEO"
    )

    coupled_video.connect(
        capacitor.pad(2)
    )

    coupled_video.connect(
        bypass_jumper.pad(2)
    )

    coupled_video.connect(
        selector.pad(1)
    )

    board.add_net(
        coupled_video
    )

    selected_net.connect(
        selector.pad(2)
    )

    return CompositeInputChannel(
        connector=connector,
        resistor=resistor,
        capacitor=capacitor,
        bypass_jumper=bypass_jumper,
        selector=selector,
    )


def add_75ohm_video_output(
    board,
    *,
    amplifier,
    amplifier_output_net: Net,
    ground: Net,
) -> VideoOutput75Ohm:
    """
    Conventional source-terminated 75-ohm composite-video output.

    Placement is derived from the amplifier's op-amp position.

    Signal flow:

        U1 OUT
          |
         TP2
          |
         R8 75R
          |
       VIDEO_OUT
          |
         TP3
          |
         J6.1

        J6.2 -> AGND
    """

    layout = HighSpeedOpAmpLayout()
    opamp = amplifier.opamp

    # --------------------------------------------------------------
    # Pre-termination measurement point
    # --------------------------------------------------------------

    p = layout.output_testpoint(
        opamp
    )

    pre_termination_testpoint = board.add(
        make_test_point(
            "TP2",
            "AMP_OUT",
            x=p.x,
            y=p.y,
        )
    )

    amplifier_output_net.connect(
        pre_termination_testpoint.pad(1)
    )

    # --------------------------------------------------------------
    # 75-ohm source termination resistor
    # --------------------------------------------------------------

    p = layout.output_resistor(
        opamp
    )

    series_resistor = board.add(
        resistor_0805(
            "R8",
            "75R",
            x=p.x,
            y=p.y,
        )
    )

    amplifier_output_net.connect(
        series_resistor.pad(1)
    )

    # --------------------------------------------------------------
    # Delivered video output net
    # --------------------------------------------------------------

    output_net = Net(
        "VIDEO_OUT"
    )

    output_net.connect(
        series_resistor.pad(2)
    )

    # --------------------------------------------------------------
    # Post-termination measurement point
    # --------------------------------------------------------------

    p = layout.final_testpoint(
        opamp
    )

    output_testpoint = board.add(
        make_test_point(
            "TP3",
            "VIDEO_OUT",
            x=p.x,
            y=p.y,
        )
    )

    output_net.connect(
        output_testpoint.pad(1)
    )

    # --------------------------------------------------------------
    # Output connector
    # --------------------------------------------------------------

    p = layout.output_connector(
        opamp
    )

    connector = board.add(
        header_1x02(
            "J6",
            "VIDEO OUT",
            x=p.x,
            y=p.y,
        )
    )

    output_net.connect(
        connector.pad(1)
    )

    ground.connect(
        connector.pad(2)
    )

    board.add_net(
        output_net
    )

    # --------------------------------------------------------------
    # Engineering constraints
    # --------------------------------------------------------------

    board.add_constraint(
        KeepShort(
            net=amplifier_output_net.name,
            max_length_mm=12.0,
        )
    )

    board.add_constraint(
        KeepShort(
            net=output_net.name,
            max_length_mm=13.0,
        )
    )

    # --------------------------------------------------------------
    # Output routing policy
    # --------------------------------------------------------------

    OutputRouter().route(
        board,
        opamp=amplifier.opamp,
        pre_testpoint=pre_termination_testpoint,
        series_resistor=series_resistor,
        output_testpoint=output_testpoint,
        connector=connector,
        amplifier_output_net=amplifier_output_net,
        video_output_net=output_net,
    )

    return VideoOutput75Ohm(
        series_resistor=series_resistor,
        pre_termination_testpoint=pre_termination_testpoint,
        output_testpoint=output_testpoint,
        connector=connector,
        output_net=output_net,
    )