from hdf.component import Component, BoardLayer
from hdf.geometry import Position

def resistor_0805(ref, value, *, x, y, rotation=0, layer=BoardLayer.FRONT, fields=None):
    return Component(
        ref=ref,
        value=value,
        footprint="Resistor_SMD:R_0805_2012Metric",
        position=Position(x, y),
        rotation=rotation,
        layer=layer,
        kind="resistor_0805",
        pads=("1", "2"),
        pad_geometry={
            "1": (-0.95, 0.0),
            "2": (0.95, 0.0),
        },
        fields=fields or {},
    )

def capacitor_0805(ref, value, *, x, y, rotation=0, layer=BoardLayer.FRONT, fields=None):
    return Component(
        ref=ref,
        value=value,
        footprint="Capacitor_SMD:C_0805_2012Metric",
        position=Position(x, y),
        rotation=rotation,
        layer=layer,
        kind="capacitor_0805",
        pads=("1", "2"),
        pad_geometry={
            "1": (-0.95, 0.0),
            "2": (0.95, 0.0),
        },
        fields=fields or {},
    )