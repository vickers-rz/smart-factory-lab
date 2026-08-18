import pytest

from smart_factory_lab.simulator import CellEvent, CellState, OpticalCell


def test_nominal_product_cycle_returns_to_idle() -> None:
    cell = OpticalCell()

    for event in (
        CellEvent.START,
        CellEvent.LOADED,
        CellEvent.ALIGNED,
        CellEvent.QUALITY_PASS,
        CellEvent.COMPLETE,
    ):
        cell.dispatch(event)

    assert cell.state is CellState.IDLE
    assert len(cell.history) == 5


def test_fault_interrupts_active_cycle_and_requires_reset() -> None:
    cell = OpticalCell()
    cell.dispatch(CellEvent.START)
    cell.dispatch(CellEvent.FAULT)

    assert cell.state is CellState.FAULT
    assert cell.dispatch(CellEvent.RESET) is CellState.IDLE


def test_invalid_transition_is_rejected() -> None:
    cell = OpticalCell()

    with pytest.raises(ValueError, match="invalid"):
        cell.dispatch(CellEvent.ALIGNED)
