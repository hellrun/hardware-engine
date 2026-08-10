from hdf.component import Component, BoardLayer
from hdf.geometry import Position

def resistor_0805(ref, value, *, x, y, rotation=0, layer=BoardLayer.FRONT, fields=None):
    return Component(ref, value, "Resistor_SMD:R_0805_2012Metric", Position(x,y), rotation, layer, "resistor_0805", fields or {})

def capacitor_0805(ref, value, *, x, y, rotation=0, layer=BoardLayer.FRONT, fields=None):
    return Component(ref, value, "Capacitor_SMD:C_0805_2012Metric", Position(x,y), rotation, layer, "capacitor_0805", fields or {})
