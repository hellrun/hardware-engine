from dataclasses import dataclass

from hdf.geometry import Position


@dataclass(frozen=True)
class LDS2RevALayout:
    """
    Board-level floorplan for the LD-S2 Composite Tap Rev A.

    Coordinates are board-local, before Board.origin_x/origin_y
    are applied by the exporter.

    Signal flow is deliberately left-to-right:

        inputs -> selectors -> TP1 -> amplifier -> output

    Power lives separately in the upper-left corner.
    """

    # ----------------------------------------------------------
    # Input channel anchors
    # ----------------------------------------------------------

    input_x: float = 7.0

    input_1_y: float = 40.0
    input_2_y: float = 28.0
    input_3_y: float = 16.0

    # ----------------------------------------------------------
    # Shared selected-video measurement
    # ----------------------------------------------------------

    selected_video_x: float = 37.0
    selected_video_y: float = 28.0

    # ----------------------------------------------------------
    # Amplifier anchor
    # ----------------------------------------------------------

    amplifier_x: float = 43.0
    amplifier_y: float = 28.0

    # ----------------------------------------------------------
    # Power region
    # ----------------------------------------------------------

    power_connector_x: float = 7.0
    power_connector_y: float = 5.0

    positive_bulk_x: float = 15.0
    positive_bulk_y: float = 5.0

    negative_bulk_x: float = 21.0
    negative_bulk_y: float = 5.0

    # ----------------------------------------------------------
    # Helpers
    # ----------------------------------------------------------

    @property
    def input_1(self) -> Position:
        return Position(
            self.input_x,
            self.input_1_y,
        )

    @property
    def input_2(self) -> Position:
        return Position(
            self.input_x,
            self.input_2_y,
        )

    @property
    def input_3(self) -> Position:
        return Position(
            self.input_x,
            self.input_3_y,
        )

    @property
    def selected_video(self) -> Position:
        return Position(
            self.selected_video_x,
            self.selected_video_y,
        )

    @property
    def amplifier(self) -> Position:
        return Position(
            self.amplifier_x,
            self.amplifier_y,
        )

    @property
    def power_connector(self) -> Position:
        return Position(
            self.power_connector_x,
            self.power_connector_y,
        )

    @property
    def positive_bulk(self) -> Position:
        return Position(
            self.positive_bulk_x,
            self.positive_bulk_y,
        )

    @property
    def negative_bulk(self) -> Position:
        return Position(
            self.negative_bulk_x,
            self.negative_bulk_y,
        )