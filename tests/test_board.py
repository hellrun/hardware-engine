import pytest

from hdf.components import resistor_0805
from hdf.net import Net, PadRef
from hdf import Board

def test_board_accepts_valid_net():
    board = Board("test", width=70, height=50)

    r1 = resistor_0805(
        "R1",
        "49.9R",
        x=10,
        y=10,
    )

    r2 = resistor_0805(
        "R2",
        "75R",
        x=20,
        y=10,
    )

    board.add(r1)
    board.add(r2)

    net = Net("VIDEO")
    net.connect(r1.pad(1))
    net.connect(r2.pad(1))

    board.add_net(net)

    assert len(board.nets) == 1
    assert board.nets[0].name == "VIDEO"


def test_board_rejects_unknown_component_in_net():
    board = Board("test", width=70, height=50)

    net = Net("VIDEO")
    net.connect(PadRef("R99", "1"))

    with pytest.raises(ValueError):
        board.add_net(net)


def test_board_rejects_duplicate_net_name():
    board = Board("test", width=70, height=50)

    r1 = resistor_0805(
        "R1",
        "49.9R",
        x=10,
        y=10,
    )

    board.add(r1)

    first = Net("VIDEO")
    first.connect(r1.pad(1))

    second = Net("VIDEO")
    second.connect(r1.pad(2))

    board.add_net(first)

    with pytest.raises(ValueError):
        board.add_net(second)

def test_board_dimensions():
    board = Board("test", width=70, height=50)
    assert board.width == 70
    assert board.height == 50

def test_mounting_hole_inside_board():
    board = Board("test", width=70, height=50)
    hole = board.add_mounting_hole("H1", 3, 3)
    assert hole.x == 3
    assert hole.y == 3
