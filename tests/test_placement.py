from hdf import Placement
from hdf.components import resistor_0805


def test_right_of():
    r1 = resistor_0805(
        "R1",
        "49.9R",
        x=10,
        y=20,
    )

    position = Placement.right_of(
        r1,
        8,
    )

    assert position.x == 18
    assert position.y == 20


def test_above():
    r1 = resistor_0805(
        "R1",
        "49.9R",
        x=10,
        y=20,
    )

    position = Placement.above(
        r1,
        4,
    )

    assert position.x == 10
    assert position.y == 16