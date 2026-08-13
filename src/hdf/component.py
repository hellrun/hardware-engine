from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from math import cos, radians, sin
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
    pin_names: Mapping[str, str] = field(default_factory=dict)
    pad_geometry: Mapping[str, tuple[float, float]] = field(
        default_factory=dict
    )
    fields: Mapping[str, str] = field(default_factory=dict)

    def __post_init__(self):
        if not self.ref.strip():
            raise ValueError(
                "Component reference cannot be empty"
            )

        if not self.value.strip():
            raise ValueError(
                f"{self.ref}: value cannot be empty"
            )

        if ":" not in self.footprint:
            raise ValueError(
                f"{self.ref}: footprint must be library-qualified"
            )

        object.__setattr__(
            self,
            "rotation",
            float(self.rotation) % 360.0,
        )

        for pad in self.pin_names:
            if pad not in self.pads:
                raise ValueError(
                    f"{self.ref}: pin name defined for "
                    f"unknown pad {pad}"
                )

        for pad in self.pad_geometry:
            if pad not in self.pads:
                raise ValueError(
                    f"{self.ref}: geometry defined for "
                    f"unknown pad {pad}"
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

    def pin(self, name: str):
        matches = [
            pad
            for pad, pin_name
            in self.pin_names.items()
            if pin_name == name
        ]

        if not matches:
            raise ValueError(
                f"{self.ref}: unknown pin name {name!r}"
            )

        if len(matches) > 1:
            raise ValueError(
                f"{self.ref}: pin name {name!r} is ambiguous"
            )

        return self.pad(
            matches[0]
        )

    def pad_position(
        self,
        number: int | str,
    ) -> Position:
        """
        Return a pad's absolute position in board-local coordinates.

        pad_geometry stores positions relative to the component origin.
        Component rotation is applied here.
        """

        pad = str(number)

        if pad not in self.pads:
            raise ValueError(
                f"{self.ref}: unknown pad {pad}"
            )

        if pad not in self.pad_geometry:
            raise ValueError(
                f"{self.ref}: no geometry defined for pad {pad}"
            )

        local_x, local_y = self.pad_geometry[pad]

        angle = radians(
            self.rotation
        )

        rotated_x = (
            local_x * cos(angle)
            - local_y * sin(angle)
        )

        rotated_y = (
            local_x * sin(angle)
            + local_y * cos(angle)
        )

        return Position(
            self.position.x + rotated_x,
            self.position.y + rotated_y,
        )

    def pin_position(
        self,
        name: str,
    ) -> Position:
        pin = self.pin(name)

        return self.pad_position(
            pin.pad
        )