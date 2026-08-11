import pytest

from hdf.components import ad8055_soic8


def test_ad8055_pad_count():
    u1 = ad8055_soic8(
        "U1",
        x=10,
        y=10,
    )

    assert len(u1.pads) == 8


def test_ad8055_pin_names():
    u1 = ad8055_soic8(
        "U1",
        x=10,
        y=10,
    )

    assert u1.pin("+IN").pad == "3"
    assert u1.pin("-IN").pad == "2"
    assert u1.pin("OUT").pad == "6"
    assert u1.pin("+VS").pad == "7"
    assert u1.pin("-VS").pad == "4"


def test_unknown_pin_name_rejected():
    u1 = ad8055_soic8(
        "U1",
        x=10,
        y=10,
    )

    with pytest.raises(ValueError):
        u1.pin("BANANA")


def test_pin_returns_component_reference():
    u1 = ad8055_soic8(
        "U1",
        x=10,
        y=10,
    )

    pin = u1.pin("OUT")

    assert pin.component == "U1"
    assert pin.pad == "6"