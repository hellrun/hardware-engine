from hdf.routing import Track


class OutputRouter:
    """
    Routing policy for a source-terminated analogue video output.

    Electrical topology:

        U1 OUT
          |
         TP2
          |
        R8 pad 1

        R8 pad 2
          |
         TP3
          |
        J6 pad 1
    """

    def __init__(
        self,
        *,
        track_width: float = 0.4,
        layer: str = "F.Cu",
    ):
        self.track_width = track_width
        self.layer = layer

    def route(
        self,
        board,
        *,
        opamp,
        pre_testpoint,
        series_resistor,
        output_testpoint,
        connector,
        amplifier_output_net,
        video_output_net,
    ):
        opamp_output = opamp.pin_position("OUT")
        tp2 = pre_testpoint.pad_position("1")
        r8_input = series_resistor.pad_position("1")
        r8_output = series_resistor.pad_position("2")
        tp3 = output_testpoint.pad_position("1")
        j6_video = connector.pad_position("1")

        tracks = [
            Track(
                net=amplifier_output_net.name,
                start=opamp_output,
                end=tp2,
                width=self.track_width,
                layer=self.layer,
            ),
            Track(
                net=amplifier_output_net.name,
                start=tp2,
                end=r8_input,
                width=self.track_width,
                layer=self.layer,
            ),
            Track(
                net=video_output_net.name,
                start=r8_output,
                end=tp3,
                width=self.track_width,
                layer=self.layer,
            ),
            Track(
                net=video_output_net.name,
                start=tp3,
                end=j6_video,
                width=self.track_width,
                layer=self.layer,
            ),
        ]

        for track in tracks:
            board.add_track(track)

        return tuple(tracks)