import pytest
from hdf import Board, Component, Position
from hdf.components import resistor_0805

def test_component_normalises_rotation():
    c = resistor_0805("R1", "49.9R", x=10, y=10, rotation=450)
    assert c.rotation == 90

def test_component_requires_library_qualified_footprint():
    with pytest.raises(ValueError):
        Component(
            ref="R1",
            value="49.9R",
            footprint="R_0805",
            position=Position(10, 10),
        )

def test_board_rejects_duplicate_reference():
    board = Board("test", width=70, height=50)
    board.add(resistor_0805("R1", "49.9R", x=10, y=10))
    with pytest.raises(ValueError):
        board.add(resistor_0805("R1", "75R", x=20, y=10))

def test_board_rejects_component_outside_outline():
    board = Board("test", width=70, height=50)
    with pytest.raises(ValueError):
        board.add(resistor_0805("R1", "49.9R", x=71, y=10))

def test_bom_key_groups_value_and_footprint():
    c = resistor_0805("R1", "49.9R", x=10, y=10)
    assert c.bom_key == ("49.9R", "Resistor_SMD:R_0805_2012Metric")

def test_component_pad_reference():
    r1 = resistor_0805(
        "R1",
        "49.9R",
        x=10,
        y=10,
    )

    ref = r1.pad(1)

    assert ref.component == "R1"
    assert ref.pad == "1"


def test_invalid_component_pad_rejected():
    r1 = resistor_0805(
        "R1",
        "49.9R",
        x=10,
        y=10,
    )

    with pytest.raises(ValueError):
        r1.pad(3)
