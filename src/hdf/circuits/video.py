from dataclasses import dataclass

from hdf import Placement
from hdf.components import (
    resistor_0805,
    capacitor_0805,
    header_1x02,
    solder_jumper,
)
from hdf.net import Net


@dataclass(frozen=True)
class CompositeInputChannel:
    connector: object
    resistor: object
    capacitor: object
    bypass_jumper: object
    selector: object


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