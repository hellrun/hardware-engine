from __future__ import annotations

from dataclasses import dataclass
from math import hypot

from hdf.geometry import Position


@dataclass(frozen=True)
class Track:
    net: str
    start: Position
    end: Position
    width: float = 0.25
    layer: str = "F.Cu"

    @property
    def length(self) -> float:
        return hypot(
            self.end.x - self.start.x,
            self.end.y - self.start.y,
        )


@dataclass(frozen=True)
class Path:
    net: str
    points: tuple[Position, ...]
    width: float = 0.25
    layer: str = "F.Cu"

    def __post_init__(self):
        if len(self.points) < 2:
            raise ValueError(
                "Path requires at least two points"
            )

        if self.width <= 0:
            raise ValueError(
                "Path width must be greater than zero"
            )

    @property
    def segments(self) -> tuple[Track, ...]:
        return tuple(
            Track(
                net=self.net,
                start=self.points[index],
                end=self.points[index + 1],
                width=self.width,
                layer=self.layer,
            )
            for index in range(
                len(self.points) - 1
            )
            if self.points[index]
            != self.points[index + 1]
        )

    @property
    def length(self) -> float:
        return sum(
            segment.length
            for segment in self.segments
        )


def manhattan_path(
    *,
    net: str,
    start: Position,
    end: Position,
    width: float = 0.25,
    layer: str = "F.Cu",
    prefer: str = "horizontal",
) -> Path:
    """
    Create a simple two-leg Manhattan path.

    prefer="horizontal":

        start ----+
                 |
                 end

    prefer="vertical":

        start
          |
          +------ end
    """

    if prefer not in (
        "horizontal",
        "vertical",
    ):
        raise ValueError(
            "prefer must be 'horizontal' or 'vertical'"
        )

    if start.x == end.x or start.y == end.y:
        return Path(
            net=net,
            points=(
                start,
                end,
            ),
            width=width,
            layer=layer,
        )

    if prefer == "horizontal":
        corner = Position(
            end.x,
            start.y,
        )

    else:
        corner = Position(
            start.x,
            end.y,
        )

    return Path(
        net=net,
        points=(
            start,
            corner,
            end,
        ),
        width=width,
        layer=layer,
    )