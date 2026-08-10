from dataclasses import dataclass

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
    """
    Add one selectable composite-video input channel.

    Electrical structure:

        Jx.1
          |
       VIDEO_IN
          |
         Rx
          |
       AFTER_R
          +------ SJx ------+
          |                 |
         Cx                 |
          |                 |
       COUPLED_VIDEO --------+
          |
        JPx.1

        JPx.2 -> shared SELECTED_VIDEO net

    Jx.2 is intentionally left unconnected for now.
    It will later join AGND.
    """

    connector = board.add(
        header_1x02(
            f"J{index}",
            label,
            x=x,
            y=y,
        )
    )

    resistor = board.add(
        resistor_0805(
            f"R{index}",
            "49.9R",
            x=x + 8,
            y=y,
        )
    )

    capacitor = board.add(
        capacitor_0805(
            f"C{index}",
            "1uF",
            x=x + 16,
            y=y,
        )
    )

    bypass_jumper = board.add(
        solder_jumper(
            f"SJ{index}",
            "DC BYPASS",
            x=x + 16,
            y=y - 4,
        )
    )

    selector = board.add(
        header_1x02(
            f"JP{index}",
            "SELECT",
            x=x + 24,
            y=y,
        )
    )

    video_in = Net(f"INPUT{index}_VIDEO_IN")
    video_in.connect(connector.pad(1))
    video_in.connect(resistor.pad(1))
    board.add_net(video_in)

    after_r = Net(f"INPUT{index}_AFTER_R")
    after_r.connect(resistor.pad(2))
    after_r.connect(capacitor.pad(1))
    after_r.connect(bypass_jumper.pad(1))
    board.add_net(after_r)

    coupled_video = Net(f"INPUT{index}_COUPLED_VIDEO")
    coupled_video.connect(capacitor.pad(2))
    coupled_video.connect(bypass_jumper.pad(2))
    coupled_video.connect(selector.pad(1))
    board.add_net(coupled_video)

    selected_net.connect(selector.pad(2))

    return CompositeInputChannel(
        connector=connector,
        resistor=resistor,
        capacitor=capacitor,
        bypass_jumper=bypass_jumper,
        selector=selector,
    )