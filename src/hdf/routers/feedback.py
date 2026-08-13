from hdf.geometry import Position
from hdf.routing import Track


class FeedbackRouter:
    """
    Routing policy for a non-inverting op-amp feedback node.

    Routes:

        feedback resistor pad 1
                  \
                   junction ---- op-amp -IN
                  /
        gain resistor pad 1

    All coordinates are derived from real component pad geometry.
    """

    def __init__(
        self,
        *,
        track_width: float = 0.25,
        junction_offset_mm: float = 0.75,
        layer: str = "F.Cu",
    ):
        self.track_width = track_width
        self.junction_offset_mm = junction_offset_mm
        self.layer = layer

    def route(
        self,
        board,
        *,
        opamp,
        feedback_resistor,
        gain_resistor,
        net,
    ):
        minus_input = opamp.pin_position(
            "-IN"
        )

        feedback_pad = feedback_resistor.pad_position(
            "1"
        )

        gain_pad = gain_resistor.pad_position(
            "1"
        )

        # The AD8055 -IN is on the left side in our preferred
        # orientation, so place the tee just outside that pad.
        junction = Position(
            minus_input.x - self.junction_offset_mm,
            minus_input.y,
        )

        tracks = [
            Track(
                net=net.name,
                start=minus_input,
                end=junction,
                width=self.track_width,
                layer=self.layer,
            ),
            Track(
                net=net.name,
                start=junction,
                end=feedback_pad,
                width=self.track_width,
                layer=self.layer,
            ),
            Track(
                net=net.name,
                start=junction,
                end=gain_pad,
                width=self.track_width,
                layer=self.layer,
            ),
        ]

        for track in tracks:
            board.add_track(
                track
            )

        return tuple(tracks)