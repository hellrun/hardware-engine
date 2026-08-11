from dataclasses import dataclass


@dataclass(frozen=True)
class KeepClose:
    component: str
    target: str
    max_distance_mm: float


@dataclass(frozen=True)
class KeepShort:
    net: str
    max_length_mm: float | None = None