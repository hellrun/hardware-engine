from dataclasses import dataclass

from hdf.components import (
    resistor_0805,
    capacitor_0805,
    ad8055_soic8,
)
from hdf.constraints import (
    KeepClose,
    KeepShort,
)
from hdf.geometry import Position
from hdf.layouts import HighSpeedOpAmpLayout
from hdf.net import Net
from hdf.routing import Track


@dataclass(frozen=True)
class NonInvertingAmplifier:
    opamp: object
    gain_resistor: object
    feedback_resistor: object
    positive_decoupler: object
    negative_decoupler: object
    input_net: Net
    output_net: Net
    feedback_net: Net
    positive_supply: Net
    negative_supply: Net
    ground: Net


def add_non_inverting_amplifier(
    board,
    *,
    ref_index: int,
    x: float,
    y: float,
    input_net: Net,
    output_net: Net,
    positive_supply: Net,
    negative_supply: Net,
    ground: Net,
    gain_resistance="499R",
    feedback_resistance="499R",
) -> NonInvertingAmplifier:

    # --------------------------------------------------------------
    # Layout strategy
    # --------------------------------------------------------------

    layout = HighSpeedOpAmpLayout()

    # --------------------------------------------------------------
    # Active device
    # --------------------------------------------------------------

    opamp = board.add(
        ad8055_soic8(
            f"U{ref_index}",
            x=x,
            y=y,
            rotation=layout.opamp_rotation,
        )
    )

    # --------------------------------------------------------------
    # Gain network
    #
    # Av = 1 + Rf / Rg
    #
    # Rf = Rg = 499R -> Av = 2
    # --------------------------------------------------------------

    gain_position = layout.gain_resistor(
        opamp
    )

    gain_resistor = board.add(
        resistor_0805(
            "R6",
            gain_resistance,
            x=gain_position.x,
            y=gain_position.y,
            rotation=90,
        )
    )

    feedback_position = layout.feedback_resistor(
        opamp
    )

    feedback_resistor = board.add(
        resistor_0805(
            "R7",
            feedback_resistance,
            x=feedback_position.x,
            y=feedback_position.y,
            rotation=90,
        )
    )

    # --------------------------------------------------------------
    # Local supply decoupling
    # --------------------------------------------------------------

    positive_position = layout.positive_decoupler(
        opamp
    )

    positive_decoupler = board.add(
        capacitor_0805(
            "C4",
            "100nF",
            x=positive_position.x,
            y=positive_position.y,
        )
    )

    negative_position = layout.negative_decoupler(
        opamp
    )

    negative_decoupler = board.add(
        capacitor_0805(
            "C5",
            "100nF",
            x=negative_position.x,
            y=negative_position.y,
        )
    )

    # --------------------------------------------------------------
    # Signal connections
    # --------------------------------------------------------------

    input_net.connect(
        opamp.pin("+IN")
    )

    output_net.connect(
        opamp.pin("OUT")
    )

    feedback_net = Net(
        f"U{ref_index}_FEEDBACK"
    )

    feedback_net.connect(
        opamp.pin("-IN")
    )

    feedback_net.connect(
        gain_resistor.pad(1)
    )

    feedback_net.connect(
        feedback_resistor.pad(1)
    )

    board.add_net(
        feedback_net
    )

    output_net.connect(
        feedback_resistor.pad(2)
    )

    ground.connect(
        gain_resistor.pad(2)
    )

    # --------------------------------------------------------------
    # Supply connections
    # --------------------------------------------------------------

    positive_supply.connect(
        opamp.pin("+VS")
    )

    positive_supply.connect(
        positive_decoupler.pad(1)
    )

    ground.connect(
        positive_decoupler.pad(2)
    )

    negative_supply.connect(
        opamp.pin("-VS")
    )

    negative_supply.connect(
        negative_decoupler.pad(1)
    )

    ground.connect(
        negative_decoupler.pad(2)
    )

    # --------------------------------------------------------------
    # First real routed copper: U1 feedback node
    #
    # Route all three endpoints:
    #
    #             R7.1
    #               \
    #                junction ---- U1 -IN
    #               /
    #             R6.1
    #
    # Coordinates come entirely from physical pad geometry.
    # --------------------------------------------------------------

    minus_input = opamp.pin_position(
        "-IN"
    )

    feedback_pad = feedback_resistor.pad_position(
        "1"
    )

    gain_pad = gain_resistor.pad_position(
        "1"
    )

    junction = Position(
        minus_input.x - 0.75,
        minus_input.y,
    )

    feedback_track_width = 0.25

    board.add_track(
        Track(
            net=feedback_net.name,
            start=minus_input,
            end=junction,
            width=feedback_track_width,
            layer="F.Cu",
        )
    )

    board.add_track(
        Track(
            net=feedback_net.name,
            start=junction,
            end=feedback_pad,
            width=feedback_track_width,
            layer="F.Cu",
        )
    )

    board.add_track(
        Track(
            net=feedback_net.name,
            start=junction,
            end=gain_pad,
            width=feedback_track_width,
            layer="F.Cu",
        )
    )

    # --------------------------------------------------------------
    # Analogue layout constraints
    # --------------------------------------------------------------

    board.add_constraint(
        KeepClose(
            component=feedback_resistor.ref,
            target=f"{opamp.ref}:-IN",
            max_distance_mm=4.5,
        )
    )

    board.add_constraint(
        KeepClose(
            component=positive_decoupler.ref,
            target=f"{opamp.ref}:+VS",
            max_distance_mm=4.5,
        )
    )

    board.add_constraint(
        KeepClose(
            component=negative_decoupler.ref,
            target=f"{opamp.ref}:-VS",
            max_distance_mm=4.5,
        )
    )

    board.add_constraint(
        KeepShort(
            net=feedback_net.name,
            max_length_mm=10.0,
        )
    )

    return NonInvertingAmplifier(
        opamp=opamp,
        gain_resistor=gain_resistor,
        feedback_resistor=feedback_resistor,
        positive_decoupler=positive_decoupler,
        negative_decoupler=negative_decoupler,
        input_net=input_net,
        output_net=output_net,
        feedback_net=feedback_net,
        positive_supply=positive_supply,
        negative_supply=negative_supply,
        ground=ground,
    )