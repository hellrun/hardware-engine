from hdf import Board

def test_board_dimensions():
    board = Board("test", width=70, height=50)
    assert board.width == 70
    assert board.height == 50

def test_mounting_hole_inside_board():
    board = Board("test", width=70, height=50)
    hole = board.add_mounting_hole("H1", 3, 3)
    assert hole.x == 3
    assert hole.y == 3
