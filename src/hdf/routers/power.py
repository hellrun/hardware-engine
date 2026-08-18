from hdf.routing import manhattan_path


class PowerRouter:
    """
    Routing policy for local op-amp supply decoupling.

    It discovers the relevant supply nets from the board rather than
    trusting net objects passed in by the caller.
    """

    def __init__(
        self,
        *,
        track_width: float = 0.5,
        layer: str = "F.Cu",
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
        positive_connector,
        negative_connector,
    ):
        # ----------------------------------------------------------
        # Discover and validate + supply
        # ----------------------------------------------------------

        plus_net = board.net_for(
            opamp.pin("+VS")
        )

        if board.net_for(
            positive_cap.pad(1)
        ) is not plus_net:
            raise ValueError(
                f"{positive_cap.ref} is not connected "
                f"to {plus_net.name}"
            )

        if board.net_for(
            positive_connector
        ) is not plus_net:
            raise ValueError(
                "Positive supply connector does not "
                f"belong to {plus_net.name}"
            )

        # ----------------------------------------------------------
        # Discover and validate - supply
        # ----------------------------------------------------------

        minus_net = board.net_for(
            opamp.pin("-VS")
        )

        if board.net_for(
            negative_cap.pad(1)
        ) is not minus_net:
            raise ValueError(
                f"{negative_cap.ref} is not connected "
                f"to {minus_net.name}"
            )

        if board.net_for(
            negative_connector
        ) is not minus_net:
            raise ValueError(
                "Negative supply connector does not "
                f"belong to {minus_net.name}"
            )

        print("PLUS NET:", plus_net.name)
        print("PLUS ENDPOINTS:")
        
        for endpoint in board.endpoints_for(plus_net):
            print(
                " ",
                endpoint.component,
                endpoint.pad,
            )
        
        print("MINUS NET:", minus_net.name)
        print("MINUS ENDPOINTS:")
        
        for endpoint in board.endpoints_for(minus_net):
            print(
                " ",
                endpoint.component,
                endpoint.pad,
            )

        # ----------------------------------------------------------
        # Physical positions
        # ----------------------------------------------------------

        plus_pin = opamp.pin_position(
            "+VS"
        )

        plus_cap = positive_cap.pad_position(
            "1"
        )

        plus_entry_component = next(
            component
            for component in board.components
            if component.ref
            == positive_connector.component
        )

        plus_entry = plus_entry_component.pad_position(
            positive_connector.pad
        )

        minus_pin = opamp.pin_position(
            "-VS"
        )

        minus_cap = negative_cap.pad_position(
            "1"
        )

        minus_entry_component = next(
            component
            for component in board.components
            if component.ref
            == negative_connector.component
        )

        minus_entry = minus_entry_component.pad_position(
            negative_connector.pad
        )

        # ----------------------------------------------------------
        # Routing
        #
        # Supply entry -> local cap -> op-amp pin
        # ----------------------------------------------------------

        paths = [
            manhattan_path(
                net=plus_net.name,
                start=plus_entry,
                end=plus_cap,
                width=self.track_width,
                layer=self.layer,
                prefer="horizontal",
            ),
            manhattan_path(
                net=plus_net.name,
                start=plus_cap,
                end=plus_pin,
                width=self.track_width,
                layer=self.layer,
                prefer="vertical",
            ),
            manhattan_path(
                net=minus_net.name,
                start=minus_entry,
                end=minus_cap,
                width=self.track_width,
                layer=self.layer,
                prefer="horizontal",
            ),
            manhattan_path(
                net=minus_net.name,
                start=minus_cap,
                end=minus_pin,
                width=self.track_width,
                layer=self.layer,
                prefer="vertical",
            ),
        ]
        
        for path in paths:
            board.add_path(
                path
            )
        
        return tuple(paths)