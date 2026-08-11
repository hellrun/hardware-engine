from hdf import Board
from hdf.circuits import add_composite_input_channel
from hdf.net import Net


def test_composite_input_channel_components():
    board = Board(
        "test",
        width=70,
        height=50,
    )

    selected = Net("SELECTED_VIDEO")

    channel = add_composite_input_channel(
        board,
        index=1,
        label="TEST",
        x=8,
        y=30,
        selected_net=selected,
    )

    assert channel.connector.ref == "J1"
    assert channel.resistor.ref == "R1"
    assert channel.capacitor.ref == "C1"
    assert channel.bypass_jumper.ref == "SJ1"
    assert channel.selector.ref == "JP1"


def test_composite_input_channel_nets():
    board = Board(
        "test",
        width=70,
        height=50,
    )

    selected = Net("SELECTED_VIDEO")

    add_composite_input_channel(
        board,
        index=1,
        label="TEST",
        x=8,
        y=30,
        selected_net=selected,
    )

    assert len(board.nets) == 3

    assert board.nets[0].name == "INPUT1_VIDEO_IN"
    assert board.nets[1].name == "INPUT1_AFTER_R"
    assert board.nets[2].name == "INPUT1_COUPLED_VIDEO"

    assert len(selected.endpoints) == 1
    assert selected.endpoints[0].component == "JP1"
    assert selected.endpoints[0].pad == "2"