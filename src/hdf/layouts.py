from dataclasses import dataclass

from hdf.geometry import Position


@dataclass(frozen=True)
class HighSpeedOpAmpLayout:
    """
    Deterministic placement strategy for a compact high-speed
    non-inverting video amplifier.

    Signal flow is left-to-right.

    With the AD8055 at 0 degrees:

        +IN / -IN are on the left
        OUT is on the right

    Relative layout:

            C4

    R6/R7   U1   TP2   R8   TP3   J6

            C5
    """

    # AD8055 orientation:
    #
    # Inputs on left, output on right.
    opamp_rotation: float = 0.0

    # Gain network
    gain_offset_x: float = -4.5
    gain_offset_y: float = 3.0

    feedback_offset_x: float = 0.0
    feedback_offset_y: float = -3.0

    # Local decoupling
    positive_decoupler_offset_x: float = 3.5
    positive_decoupler_offset_y: float = -4.0

    negative_decoupler_offset_x: float = 0.0
    negative_decoupler_offset_y: float = 4.0

    # Output chain
    output_testpoint_offset_x: float = 7.0
    output_testpoint_offset_y: float = 0.0

    output_resistor_offset_x: float = 13.0
    output_resistor_offset_y: float = 0.0

    final_testpoint_offset_x: float = 19.0
    final_testpoint_offset_y: float = 0.0

    output_connector_offset_x: float = 25.0
    output_connector_offset_y: float = 0.0

    def gain_resistor(self, opamp) -> Position:
        return Position(
            opamp.position.x + self.gain_offset_x,
            opamp.position.y + self.gain_offset_y,
        )

    def feedback_resistor(self, opamp) -> Position:
        return Position(
            opamp.position.x + self.feedback_offset_x,
            opamp.position.y + self.feedback_offset_y,
        )

    def positive_decoupler(self, opamp) -> Position:
        return Position(
            opamp.position.x
            + self.positive_decoupler_offset_x,
            opamp.position.y
            + self.positive_decoupler_offset_y,
        )

    def negative_decoupler(self, opamp) -> Position:
        return Position(
            opamp.position.x
            + self.negative_decoupler_offset_x,
            opamp.position.y
            + self.negative_decoupler_offset_y,
        )

    def output_testpoint(self, opamp) -> Position:
        return Position(
            opamp.position.x
            + self.output_testpoint_offset_x,
            opamp.position.y
            + self.output_testpoint_offset_y,
        )

    def output_resistor(self, opamp) -> Position:
        return Position(
            opamp.position.x
            + self.output_resistor_offset_x,
            opamp.position.y
            + self.output_resistor_offset_y,
        )

    def final_testpoint(self, opamp) -> Position:
        return Position(
            opamp.position.x
            + self.final_testpoint_offset_x,
            opamp.position.y
            + self.final_testpoint_offset_y,
        )

    def output_connector(self, opamp) -> Position:
        return Position(
            opamp.position.x
            + self.output_connector_offset_x,
            opamp.position.y
            + self.output_connector_offset_y,
        )