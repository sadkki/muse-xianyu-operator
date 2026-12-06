from dataclasses import dataclass, field
from typing import Protocol


@dataclass
class Capability:
    name: str
    status: str  # OK / BLOCKED / NOT_RUN / UNSUPPORTED
    detail: str = ""
    actions: list[str] = field(default_factory=list)


class Adapter(Protocol):
    name: str

    def detect(self) -> Capability: ...
