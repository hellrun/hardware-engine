from hdf import Board
from hdf.components import resistor_0805, capacitor_0805, header_1x02, header_1x03, make_test_point, solder_jumper

def build_board():
    b = Board("LD-S2 COMPOSITE TAP REV-A1 DEV", 70, 50, 2)
    for ref,x,y in [("H1",3,3),("H2",67,3),("H3",3,47),("H4",67,47)]:
        b.add_mounting_hole(ref,x,y)

    b.add(header_1x02("J1","CN13-3",x=8,y=39))
    b.add(resistor_0805("R1","49.9R",x=16,y=39))
    b.add(capacitor_0805("C1","1uF",x=24,y=39))
    b.add(solder_jumper("SJ1","DC BYPASS",x=24,y=35))
    b.add(header_1x02("JP1","SELECT",x=32,y=39))
    b.add(make_test_point("TP1","VIN",x=40,y=39))
    b.add(header_1x03("J5","+5 / AGND / -5",x=8,y=8))
    return b
