from hdf.component import Component, BoardLayer
from hdf.geometry import Position

def header_1x02(ref, value, *, x, y, rotation=0, layer=BoardLayer.FRONT, fields=None):
    return Component(ref, value, "Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical", Position(x,y), rotation, layer, "header_1x02", fields or {})

def header_1x03(ref, value, *, x, y, rotation=0, layer=BoardLayer.FRONT, fields=None):
    return Component(ref, value, "Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical", Position(x,y), rotation, layer, "header_1x03", fields or {})
