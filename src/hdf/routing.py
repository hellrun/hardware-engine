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