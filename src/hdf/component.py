from __future__ import annotations
from dataclasses import dataclass, field
from enum import Enum
from typing import Mapping
from hdf.geometry import Position

class BoardLayer(str, Enum):
    FRONT = "F.Cu"
    BACK = "B.Cu"

@dataclass(frozen=True)
class Component:
    """
    Generic physical PCB component.

    Electrical connectivity is deliberately separate and will be introduced
    by the Net model in a later milestone.
    """
    ref: str
    value: str
    footprint: str
    position: Position
    rotation: float = 0.0
    layer: BoardLayer = BoardLayer.FRONT
    kind: str = "generic"
    fields: Mapping[str, str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.ref or not self.ref.strip():
            raise ValueError("Component reference cannot be empty")
        if not self.value or not self.value.strip():
            raise ValueError(f"{self.ref}: component value cannot be empty")
        if not self.footprint or ":" not in self.footprint:
            raise ValueError(
                f"{self.ref}: footprint must be a KiCad library identifier "
                "such as 'Resistor_SMD:R_0805_2012Metric'"
            )
        object.__setattr__(self, "rotation", float(self.rotation) % 360.0)

    @property
    def bom_key(self) -> tuple[str, str]:
        return (self.value, self.footprint)
