from dataclasses import dataclass


@dataclass(frozen=True)
class PlacementConstraint:
    pass


@dataclass(frozen=True)
class Near(PlacementConstraint):
    component: str
    pin: str
    max_distance: float


@dataclass(frozen=True)
class PreferredSide(PlacementConstraint):
    component: str
    side: str


@dataclass(frozen=True)
class NoOverlap(PlacementConstraint):
    pass