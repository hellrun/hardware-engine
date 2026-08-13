import importlib.util
from pathlib import Path


def load_layout_class():
    path = Path(
        "projects/ld_s2_tap/layout.py"
    )

    spec = importlib.util.spec_from_file_location(
        "ld_s2_layout",
        path,
    )

    module = importlib.util.module_from_spec(
        spec
    )

    spec.loader.exec_module(
        module
    )

    return module.LDS2RevALayout


def test_signal_flow_moves_left_to_right():
    Layout = load_layout_class()

    layout = Layout()

    assert layout.input_2.x < layout.selected_video.x
    assert layout.selected_video.x < layout.amplifier.x


def test_inputs_are_vertically_ordered():
    Layout = load_layout_class()

    layout = Layout()

    assert layout.input_3.y < layout.input_2.y
    assert layout.input_2.y < layout.input_1.y


def test_power_is_separate_from_signal_region():
    Layout = load_layout_class()

    layout = Layout()

    assert layout.power_connector.y < layout.input_3.y