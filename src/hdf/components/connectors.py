from hdf.component import Component, BoardLayer
from hdf.geometry import Position


def header_1x02(
    ref,
    value,
    *,
    x,
    y,
    rotation=0,
    layer=BoardLayer.FRONT,
    fields=None,
):
    return Component(
        ref=ref,
        value=value,
        footprint=(
            "Connector_PinHeader_2.54mm:"
            "PinHeader_1x02_P2.54mm_Vertical"
        ),
        position=Position(x, y),
        rotation=rotation,
        layer=layer,
        kind="header_1x02",
        pads=("1", "2"),
        pad_geometry={
            "1": (0.0, 0.0),
            "2": (0.0, 2.54),
        },
        fields=fields or {},
    )


def header_1x03(
    ref,
    value,
    *,
    x,
    y,
    rotation=0,
    layer=BoardLayer.FRONT,
    fields=None,
):
    return Component(
        ref=ref,
        value=value,
        footprint=(
            "Connector_PinHeader_2.54mm:"
            "PinHeader_1x03_P2.54mm_Vertical"
        ),
        position=Position(x, y),
        rotation=rotation,
        layer=layer,
        kind="header_1x03",
        pads=("1", "2", "3"),
        pad_geometry={
            "1": (0.0, 0.0),
            "2": (0.0, 2.54),
            "3": (0.0, 5.08),
        },
        fields=fields or {},
    )