from __future__ import annotations
from dataclasses import dataclass

@dataclass(frozen=True)
class Position:
    """A physical PCB coordinate in millimetres."""
    x: float
    y: float

    def translated(self, dx: float = 0.0, dy: float = 0.0) -> "Position":
        return Position(self.x + dx, self.y + dy)
