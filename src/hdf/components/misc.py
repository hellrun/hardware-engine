from hdf.component import Component, BoardLayer
from hdf.geometry import Position

def make_test_point(ref, value, *, x, y, rotation=0, layer=BoardLayer.FRONT, fields=None):
    return Component(ref, value, "TestPoint:TestPoint_THTPad_D1.5mm_Drill0.7mm", Position(x,y), rotation, layer, "test_point", fields or {})

def solder_jumper(ref, value="OPEN", *, x, y, rotation=0, layer=BoardLayer.FRONT, fields=None):
    return Component(ref, value, "Jumper:SolderJumper-2_P1.3mm_Open_TrianglePad1.0x1.5mm", Position(x,y), rotation, layer, "solder_jumper", fields or {})
