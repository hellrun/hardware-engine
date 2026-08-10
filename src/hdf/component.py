from dataclasses import dataclass, field
from enum import Enum
from typing import Mapping
from hdf.geometry import Position

class BoardLayer(str, Enum):
    FRONT = "F.Cu"
    BACK = "B.Cu"

@dataclass(frozen=True)
class Component:
    ref: str
    value: str
    footprint: str
    position: Position
    rotation: float = 0.0
    layer: BoardLayer = BoardLayer.FRONT
    kind: str = "generic"
    fields: Mapping[str, str] = field(default_factory=dict)
    @property

    def bom_key(self):
        return (
            self.value,
            self.footprint,
        )

    def __post_init__(self):
        if not self.ref.strip():
            raise ValueError("Component reference cannot be empty")
        if not self.value.strip():
            raise ValueError(f"{self.ref}: value cannot be empty")
        if ":" not in self.footprint:
            raise ValueError(f"{self.ref}: footprint must be library-qualified")
        object.__setattr__(self, "rotation", float(self.rotation) % 360.0)
