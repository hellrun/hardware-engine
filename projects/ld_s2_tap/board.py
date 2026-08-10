from hdf import Board
from hdf.components import resistor_0805

def build_board() -> Board:
    board = Board(
        name="LD-S2 COMPOSITE TAP REV-A1 DEV",
        width=70.0,
        height=50.0,
        layers=2,
    )

    board.add_mounting_hole("H1", x=3.0,  y=3.0)
    board.add_mounting_hole("H2", x=67.0, y=3.0)
    board.add_mounting_hole("H3", x=3.0,  y=47.0)
    board.add_mounting_hole("H4", x=67.0, y=47.0)

    board.add(
        resistor_0805(
            "R1",
            "49.9R",
            x=15.0,
            y=39.0,
            fields={
                "tolerance": "1%",
                "purpose": "input isolation",
            },
        )
    )

    return board
