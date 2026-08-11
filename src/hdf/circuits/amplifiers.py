from dataclasses import dataclass

from hdf import Placement
from hdf.components import (
    resistor_0805,
    capacitor_0805,
    ad8055_soic8,
)
from hdf.net import Net
from hdf.constraints import KeepClose, KeepShort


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
    # Active device
    # --------------------------------------------------------------

    opamp = board.add(
        ad8055_soic8(
            f"U{ref_index}",
            x=x,
            y=y,
        )
    )

    # --------------------------------------------------------------
    # Gain network
    #
    # Non-inverting gain:
    #
    #        Av = 1 + Rf / Rg
    #
    # With Rf = Rg = 499R:
    #
    #        Av = 2
    # --------------------------------------------------------------

    gain_position = Placement.below(
        opamp,
        7,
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

    feedback_position = Placement.right_of(
        gain_resistor,
        6,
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

    positive_decoupler_position = Placement.above(
        opamp,
        6,
    )

    positive_decoupler = board.add(
        capacitor_0805(
            "C4",
            "100nF",
            x=positive_decoupler_position.x,
            y=positive_decoupler_position.y,
        )
    )

    negative_decoupler_position = Placement.below(
        opamp,
        12,
    )

    negative_decoupler = board.add(
        capacitor_0805(
            "C5",
            "100nF",
            x=negative_decoupler_position.x,
            y=negative_decoupler_position.y,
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

    board.add_constraint(
        KeepClose(
            component=feedback_resistor.ref,
            target=f"{opamp.ref}:-IN",
            max_distance_mm=2.0,
        )
    )
    
    board.add_constraint(
        KeepClose(
            component=positive_decoupler.ref,
            target=f"{opamp.ref}:+VS",
            max_distance_mm=2.0,
        )
    )
    
    board.add_constraint(
        KeepClose(
            component=negative_decoupler.ref,
            target=f"{opamp.ref}:-VS",
            max_distance_mm=2.0,
        )
    )
    
    board.add_constraint(
        KeepShort(
            net=feedback_net.name,
            max_length_mm=5.0,
        )
    )