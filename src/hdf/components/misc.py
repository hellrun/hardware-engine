from hdf.component import Component, BoardLayer
from hdf.geometry import Position

def make_test_point(ref, value, *, x, y, rotation=0, layer=BoardLayer.FRONT, fields=None):
    return Component(
        ref=ref,
        value=value,
        footprint="TestPoint:TestPoint_THTPad_D1.5mm_Drill0.7mm",
        position=Position(x, y),
        rotation=rotation,  
        layer=layer,
        kind="test_point",
        pads=("1",),
        pad_geometry={
            "1": (0.0, 0.0),
        },
        fields=fields or {},
    )

def solder_jumper(ref, value="OPEN", *, x, y, rotation=0, layer=BoardLayer.FRONT, fields=None):
    return Component(
        ref=ref,
        value=value,
        footprint="Jumper:SolderJumper-2_P1.3mm_Open_TrianglePad1.0x1.5mm",
        position=Position(x, y),
        rotation=rotation,
        layer=layer,
        kind="solder_jumper",
        pads=("1", "2"),
        fields=fields or {},
    )
