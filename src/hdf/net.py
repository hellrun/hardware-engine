from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class PadRef:
    component: str
    pad: str

    def __post_init__(self):
        if not self.component.strip():
            raise ValueError("Component reference cannot be empty")

        if not self.pad.strip():
            raise ValueError("Pad number cannot be empty")


@dataclass
class Net:
    name: str
    endpoints: list[PadRef] = field(default_factory=list)

    def __post_init__(self):
        if not self.name.strip():
            raise ValueError("Net name cannot be empty")

    def connect(self, endpoint: PadRef) -> PadRef:
        if endpoint in self.endpoints:
            raise ValueError(
                f"{endpoint.component}.{endpoint.pad} "
                f"is already connected to net {self.name}"
            )

        self.endpoints.append(endpoint)
        return endpoint

    def __len__(self):
        return len(self.endpoints)