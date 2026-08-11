from hdf import Board
from hdf.circuits import add_non_inverting_amplifier
from hdf.net import Net


def test_non_inverting_amplifier_components():
    board = Board(
        "test",
        width=100,
        height=80,
    )

    input_net = Net("INPUT")
    output_net = Net("OUTPUT")
    plus = Net("+5V")
    minus = Net("-5V")
    ground = Net("AGND")

    amp = add_non_inverting_amplifier(
        board,
        ref_index=1,
        x=50,
        y=30,
        input_net=input_net,
        output_net=output_net,
        positive_supply=plus,
        negative_supply=minus,
        ground=ground,
    )

    assert amp.opamp.ref == "U1"
    assert amp.opamp.value == "AD8055ARZ"
    assert amp.gain_resistor.value == "499R"
    assert amp.feedback_resistor.value == "499R"


def test_non_inverting_amplifier_connections():
    board = Board(
        "test",
        width=100,
        height=80,
    )

    input_net = Net("INPUT")
    output_net = Net("OUTPUT")
    plus = Net("+5V")
    minus = Net("-5V")
    ground = Net("AGND")

    amp = add_non_inverting_amplifier(
        board,
        ref_index=1,
        x=50,
        y=30,
        input_net=input_net,
        output_net=output_net,
        positive_supply=plus,
        negative_supply=minus,
        ground=ground,
    )

    assert amp.opamp.pin("+IN") in input_net.endpoints
    assert amp.opamp.pin("OUT") in output_net.endpoints
    assert amp.opamp.pin("+VS") in plus.endpoints
    assert amp.opamp.pin("-VS") in minus.endpoints