from hdf.geometry import Position


class Placement:
    """
    Relative placement helpers.

    These functions express component placement relative to an
    existing component rather than repeating coordinate arithmetic
    throughout circuit definitions.
    """

    @staticmethod
    def right_of(component, distance: float) -> Position:
        return Position(
            component.position.x + distance,
            component.position.y,
        )

    @staticmethod
    def left_of(component, distance: float) -> Position:
        return Position(
            component.position.x - distance,
            component.position.y,
        )

    @staticmethod
    def above(component, distance: float) -> Position:
        return Position(
            component.position.x,
            component.position.y - distance,
        )

    @staticmethod
    def below(component, distance: float) -> Position:
        return Position(
            component.position.x,
            component.position.y + distance,
        )