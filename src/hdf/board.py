from __future__ import annotations
from dataclasses import dataclass, field
from hdf.component import Component
from hdf.geometry import Position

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
    mounting_holes: list[MountingHole] = field(default_factory=list)
    components: list[Component] = field(default_factory=list)

    def add_mounting_hole(self, ref: str, x: float, y: float, diameter: float = 3.2) -> MountingHole:
        self._validate_point(Position(x, y))
        hole = MountingHole(ref=ref, x=x, y=y, diameter=diameter)
        self.mounting_holes.append(hole)
        return hole

    def add(self, component: Component) -> Component:
        self._validate_point(component.position)
        if any(existing.ref == component.ref for existing in self.components):
            raise ValueError(f"Duplicate reference designator: {component.ref}")
        self.components.append(component)
        return component

    def _validate_point(self, position: Position) -> None:
        if not (0 <= position.x <= self.width and 0 <= position.y <= self.height):
            raise ValueError(
                f"Point ({position.x}, {position.y}) is outside "
                f"{self.width} x {self.height} mm board"
            )

    @property
    def right(self) -> float:
        return self.origin_x + self.width

    @property
    def bottom(self) -> float:
        return self.origin_y + self.height
