import pytest

from hdf.net import Net, PadRef


def test_pad_ref():
    ref = PadRef("R1", "1")

    assert ref.component == "R1"
    assert ref.pad == "1"


def test_connect_endpoint():
    net = Net("VIDEO_IN")

    net.connect(
        PadRef("J1", "1")
    )

    net.connect(
        PadRef("R1", "1")
    )

    assert len(net) == 2


def test_duplicate_endpoint_rejected():
    net = Net("VIDEO_IN")

    endpoint = PadRef("R1", "1")

    net.connect(endpoint)

    with pytest.raises(ValueError):
        net.connect(endpoint)


def test_empty_net_name_rejected():
    with pytest.raises(ValueError):
        Net("")