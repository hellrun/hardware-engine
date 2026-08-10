from __future__ import annotations
from typing import Mapping
from hdf.component import BoardLayer, Component
from hdf.geometry import Position

def resistor_0805(
    ref: str,
    value: str,
    *,
    x: float,
    y: float,
    rotation: float = 0.0,
    layer: BoardLayer = BoardLayer.FRONT,
    fields: Mapping[str, str] | None = None,
) -> Component:
    return Component(
        ref=ref,
        value=value,
        footprint="Resistor_SMD:R_0805_2012Metric",
        position=Position(x, y),
        rotation=rotation,
        layer=layer,
        kind="resistor_0805",
        fields=fields or {},
    )
