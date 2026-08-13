from dataclasses import dataclass, field

from hdf.component import Component
from hdf.net import Net, PadRef
from hdf.routing import Track


@dataclass(frozen=True)
class MountingHole:
    ref: str
    x: float
    y: float
    diameter: float = 3.2


@dataclass
class Board:
    name: str
    width: float
    height: float
    layers: int = 2
    origin_x: float = 20.0
    origin_y: float = 20.0

    mounting_holes: list[MountingHole] = field(
        default_factory=list
    )

    components: list[Component] = field(
        default_factory=list
    )

    nets: list[Net] = field(
        default_factory=list
    )

    tracks: list[Track] = field(
        default_factory=list
    )

    constraints: list = field(
        default_factory=list
    )

    def add_net(self, net: Net) -> Net:
        if any(
            existing.name == net.name
            for existing in self.nets
        ):
            raise ValueError(
                f"Duplicate net name: {net.name}"
            )

        component_refs = {
            component.ref
            for component in self.components
        }

        for endpoint in net.endpoints:
            if endpoint.component not in component_refs:
                raise ValueError(
                    f"Net {net.name}: unknown component "
                    f"{endpoint.component}"
                )

            component = next(
                component
                for component in self.components
                if component.ref == endpoint.component
            )

            if endpoint.pad not in component.pads:
                raise ValueError(
                    f"Net {net.name}: {endpoint.component} "
                    f"has no pad {endpoint.pad}"
                )

        self.nets.append(
            net
        )

        return net

    def net_for(
        self,
        endpoint: PadRef,
    ) -> Net:
        """
        Return the net connected to an endpoint.

        Raises ValueError if the endpoint is not connected.

        Raises ValueError if the endpoint appears on more than
        one net, since that represents an invalid board model.
        """

        matches = [
            net
            for net in self.nets
            if endpoint in net.endpoints
        ]

        if not matches:
            raise ValueError(
                f"No net connected to "
                f"{endpoint.component}:{endpoint.pad}"
            )

        if len(matches) > 1:
            names = ", ".join(
                net.name
                for net in matches
            )

            raise ValueError(
                f"{endpoint.component}:{endpoint.pad} "
                f"is connected to multiple nets: {names}"
            )

        return matches[0]

    def endpoints_for(
        self,
        net: Net | str,
    ) -> tuple[PadRef, ...]:
        """
        Return every endpoint attached to a net.

        The net may be supplied either as a Net object or by name.
        """

        if isinstance(
            net,
            str,
        ):
            matches = [
                existing
                for existing in self.nets
                if existing.name == net
            ]

            if not matches:
                raise ValueError(
                    f"Unknown net: {net}"
                )

            selected = matches[0]

        else:
            if net not in self.nets:
                raise ValueError(
                    f"Net not registered with board: "
                    f"{net.name}"
                )

            selected = net

        return tuple(
            selected.endpoints
        )

    def add_track(
        self,
        track: Track,
    ) -> Track:
        if not any(
            net.name == track.net
            for net in self.nets
        ):
            raise ValueError(
                f"Track references unknown net: {track.net}"
            )

        self._check(
            track.start.x,
            track.start.y,
        )

        self._check(
            track.end.x,
            track.end.y,
        )

        if track.width <= 0:
            raise ValueError(
                "Track width must be greater than zero"
            )

        self.tracks.append(
            track
        )

        return track

    def add_constraint(
        self,
        constraint,
    ):
        self.constraints.append(
            constraint
        )

        return constraint

    def _check(
        self,
        x,
        y,
    ):
        if not (
            0 <= x <= self.width
            and 0 <= y <= self.height
        ):
            raise ValueError(
                f"Point ({x},{y}) outside board"
            )

    def add_mounting_hole(
        self,
        ref,
        x,
        y,
        diameter=3.2,
    ):
        self._check(
            x,
            y,
        )

        hole = MountingHole(
            ref,
            x,
            y,
            diameter,
        )

        self.mounting_holes.append(
            hole
        )

        return hole

    def add(
        self,
        component,
    ):
        self._check(
            component.position.x,
            component.position.y,
        )

        if any(
            existing.ref == component.ref
            for existing in self.components
        ):
            raise ValueError(
                f"Duplicate reference: {component.ref}"
            )

        self.components.append(
            component
        )

        return component

    @property
    def right(self):
        return (
            self.origin_x
            + self.width
        )

    @property
    def bottom(self):
        return (
            self.origin_y
            + self.height
        )