from dataclasses import dataclass

from hdf.geometry import Position


@dataclass(frozen=True)
class HighSpeedOpAmpLayout:
    """
    Deterministic placement strategy for a small high-speed
    non-inverting op-amp stage.

    This is not an optimiser.

    It provides a sensible analogue starting arrangement:

        C+
         |
    Rg  U1  Rf
         |
        C-

    The feedback resistor is placed on the output / inverting-input
    side of U1, while the supply decouplers sit immediately above and
    below the amplifier.

    Distances are measured between component placement origins.
    """

    feedback_offset_x: float = -1.5
    gain_offset_x: float = -4.0
    gain_offset_y: float = 3.5
    positive_decoupler_offset_y: float = -4.0
    negative_decoupler_offset_y: float = 4.0

    def feedback_resistor(self, opamp) -> Position:
        return Position(
            opamp.position.x + self.feedback_offset_x,
            opamp.position.y,
        )

    def gain_resistor(self, opamp) -> Position:
        return Position(
            opamp.position.x + self.gain_offset_x,
            opamp.position.y + self.gain_offset_y,
        )

    def positive_decoupler(self, opamp) -> Position:
        return Position(
            opamp.position.x,
            opamp.position.y
            + self.positive_decoupler_offset_y,
        )

    def negative_decoupler(self, opamp) -> Position:
        return Position(
            opamp.position.x,
            opamp.position.y
            + self.negative_decoupler_offset_y,
        )