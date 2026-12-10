from dataclasses import dataclass, field
from enum import Enum

class StepKind(str, Enum):
    MANUAL="manual"; AUTOMATED="automated"; DECISION="decision"; WAIT="wait"

@dataclass
class Step:
    name: str
    minutes: float
    kind: StepKind = StepKind.MANUAL
    error_rate: float = 0.0
    owner: str = ""
    automation_candidate: bool = False
    def validate(self):
        if self.minutes < 0: raise ValueError("minutes cannot be negative")
        if not 0 <= self.error_rate <= 1: raise ValueError("error_rate must be 0..1")

@dataclass
class Process:
    name: str
    steps: list[Step] = field(default_factory=list)
    volume_per_month: int = 0
    hourly_cost_brl: float = 0.0
    def validate(self):
        if self.volume_per_month < 0: raise ValueError("volume cannot be negative")
        for s in self.steps: s.validate()
