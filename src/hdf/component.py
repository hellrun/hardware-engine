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
    ref: str
    value: str
    footprint: str
    position: Position
    rotation: float = 0.0
    layer: BoardLayer = BoardLayer.FRONT
    kind: str = "generic"
    pads: tuple[str, ...] = ()
    fields: Mapping[str, str] = field(default_factory=dict)

    def __post_init__(self):
        if not self.ref.strip():
            raise ValueError("Component reference cannot be empty")

        if not self.value.strip():
            raise ValueError(f"{self.ref}: value cannot be empty")

        if ":" not in self.footprint:
            raise ValueError(
                f"{self.ref}: footprint must be library-qualified"
            )

        object.__setattr__(
            self,
            "rotation",
            float(self.rotation) % 360.0,
        )

    @property
    def bom_key(self):
        return (
            self.value,
            self.footprint,
        )

    def pad(self, number: int | str):
        from hdf.net import PadRef

        pad = str(number)

        if pad not in self.pads:
            raise ValueError(
                f"{self.ref}: unknown pad {pad}; "
                f"valid pads: {', '.join(self.pads)}"
            )

        return PadRef(
            component=self.ref,
            pad=pad,
        )