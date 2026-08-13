from hdf.routing import Track


class PowerRouter:
    """
    Routing policy for local op-amp supply decoupling.

    Routes:

        +5V ---- C4 ---- +VS

        -5V ---- C5 ---- -VS
    """

    def __init__(
        self,
        *,
        track_width=0.40,
        layer="F.Cu",
    ):
        self.track_width = track_width
        self.layer = layer

    def route(
        self,
        board,
        *,
        opamp,
        positive_cap,
        negative_cap,
        positive_supply,
        negative_supply,
    ):
        tracks = [

            # +5V -> C4

            Track(
                net=positive_supply.name,
                start=positive_cap.pad_position("1"),
                end=opamp.pin_position("+VS"),
                width=self.track_width,
                layer=self.layer,
            ),

            # C4 -> +VS

            Track(
                net=positive_supply.name,
                start=positive_supply.source_position,
                end=positive_cap.pad_position("1"),
                width=self.track_width,
                layer=self.layer,
            ),

            # -5V -> C5

            Track(
                net=negative_supply.name,
                start=negative_cap.pad_position("1"),
                end=opamp.pin_position("-VS"),
                width=self.track_width,
                layer=self.layer,
            ),

            # C5 -> -5V

            Track(
                net=negative_supply.name,
                start=negative_supply.source_position,
                end=negative_cap.pad_position("1"),
                width=self.track_width,
                layer=self.layer,
            ),

        ]

        for track in tracks:
            board.add_track(track)

        return tuple(tracks)