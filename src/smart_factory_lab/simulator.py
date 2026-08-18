"""Minimal deterministic state model for an optoelectronic inspection cell."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum


class CellState(StrEnum):
    IDLE = "idle"
    LOADING = "loading"
    ALIGNING = "aligning"
    INSPECTING = "inspecting"
    PASS = "pass"
    REWORK = "rework"
    FAULT = "fault"
    MAINTENANCE = "maintenance"


class CellEvent(StrEnum):
    START = "start"
    LOADED = "loaded"
    ALIGNED = "aligned"
    QUALITY_PASS = "quality_pass"
    QUALITY_FAIL = "quality_fail"
    RESET = "reset"
    FAULT = "fault"
    MAINTENANCE = "maintenance"
    COMPLETE = "complete"


TRANSITIONS: dict[tuple[CellState, CellEvent], CellState] = {
    (CellState.IDLE, CellEvent.START): CellState.LOADING,
    (CellState.LOADING, CellEvent.LOADED): CellState.ALIGNING,
    (CellState.ALIGNING, CellEvent.ALIGNED): CellState.INSPECTING,
    (CellState.INSPECTING, CellEvent.QUALITY_PASS): CellState.PASS,
    (CellState.INSPECTING, CellEvent.QUALITY_FAIL): CellState.REWORK,
    (CellState.PASS, CellEvent.COMPLETE): CellState.IDLE,
    (CellState.REWORK, CellEvent.COMPLETE): CellState.IDLE,
    (CellState.FAULT, CellEvent.RESET): CellState.IDLE,
    (CellState.MAINTENANCE, CellEvent.COMPLETE): CellState.IDLE,
}


@dataclass(frozen=True)
class TransitionRecord:
    previous: CellState
    event: CellEvent
    current: CellState


@dataclass
class OpticalCell:
    """A deliberately small control-domain model used by later milestones."""

    state: CellState = CellState.IDLE
    history: list[TransitionRecord] = field(default_factory=list)

    def dispatch(self, event: CellEvent) -> CellState:
        if event is CellEvent.FAULT and self.state is not CellState.MAINTENANCE:
            next_state = CellState.FAULT
        elif event is CellEvent.MAINTENANCE and self.state is CellState.IDLE:
            next_state = CellState.MAINTENANCE
        else:
            try:
                next_state = TRANSITIONS[(self.state, event)]
            except KeyError as exc:
                raise ValueError(f"event {event.value!r} is invalid in state {self.state.value!r}") from exc

        previous = self.state
        self.state = next_state
        self.history.append(TransitionRecord(previous, event, next_state))
        return self.state


def main() -> None:
    cell = OpticalCell()
    events = (
        CellEvent.START,
        CellEvent.LOADED,
        CellEvent.ALIGNED,
        CellEvent.QUALITY_PASS,
        CellEvent.COMPLETE,
    )
    for event in events:
        previous = cell.state
        current = cell.dispatch(event)
        print(f"{previous.value:>10} --{event.value:>12}--> {current.value}")


if __name__ == "__main__":
    main()
