from hdf.component import (
    BoardLayer,
    Component,
)
from hdf.geometry import Position


def ad8055_soic8(
    ref,
    *,
    x,
    y,
    rotation=0,
    layer=BoardLayer.FRONT,
    fields=None,
):
    return Component(
        ref=ref,
        value="AD8055ARZ",
        footprint=(
            "Package_SO:"
            "SOIC-8_3.9x4.9mm_P1.27mm"
        ),
        position=Position(
            x,
            y,
        ),
        rotation=rotation,
        layer=layer,
        kind="ad8055_soic8",
        pads=(
            "1",
            "2",
            "3",
            "4",
            "5",
            "6",
            "7",
            "8",
        ),
        pin_names={
            "1": "NC1",
            "2": "-IN",
            "3": "+IN",
            "4": "-VS",
            "5": "NC2",
            "6": "OUT",
            "7": "+VS",
            "8": "NC3",
        },
        pad_geometry={
            "1": (-2.475, -1.905),
            "2": (-2.475, -0.635),
            "3": (-2.475, 0.635),
            "4": (-2.475, 1.905),
            "5": (2.475, 1.905),
            "6": (2.475, 0.635),
            "7": (2.475, -0.635),
            "8": (2.475, -1.905),
        },
        fields=fields or {},
    )