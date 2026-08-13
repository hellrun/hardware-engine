import pytest

from hdf.components import ad8055_soic8


def test_ad8055_minus_input_position():
    u1 = ad8055_soic8(
        "U1",
        x=20,
        y=20,
    )

    position = u1.pin_position(
        "-IN"
    )

    assert position.x == pytest.approx(
        17.525
    )

    assert position.y == pytest.approx(
        19.365
    )


def test_ad8055_output_position():
    u1 = ad8055_soic8(
        "U1",
        x=20,
        y=20,
    )

    position = u1.pin_position(
        "OUT"
    )

    assert position.x == pytest.approx(
        22.475
    )

    assert position.y == pytest.approx(
        20.635
    )


def test_pad_geometry_respects_rotation():
    u1 = ad8055_soic8(
        "U1",
        x=20,
        y=20,
        rotation=90,
    )

    position = u1.pin_position(
        "-IN"
    )

    assert position.x == pytest.approx(
        20.635
    )

    assert position.y == pytest.approx(
        17.525
    )