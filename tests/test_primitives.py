from hdf.components import resistor_0805, capacitor_0805, header_1x02, header_1x03, make_test_point, solder_jumper

def test_kinds():
    assert resistor_0805("R1","1k",x=1,y=1).kind == "resistor_0805"
    assert capacitor_0805("C1","1u",x=1,y=1).kind == "capacitor_0805"
    assert header_1x02("J1","IN",x=1,y=1).kind == "header_1x02"
    assert header_1x03("J2","PWR",x=1,y=1).kind == "header_1x03"
    assert make_test_point("TP1","VIN",x=1,y=1).kind == "test_point"
    assert solder_jumper("SJ1",x=1,y=1).kind == "solder_jumper"
