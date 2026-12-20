"""Tests for the vertical slice: REGEN-SYS-004, -009, -017, -019 (+ -018, UNIT-001).

One test function per requirement ID, named after the ID. Parametrized cases
cover the nominal value and the boundary values stated in the requirement.
"""
import pytest

from regen.battery_limits import estimate_max_charge_torque
from regen.compute_regen_torque import (
    CYCLE_MS,
    apply_low_speed_ramp,
    compute_regen_torque,
)

NOMINAL = 150.0


# --- REGEN-SYS-004 -----------------------------------------------------------
@pytest.mark.parametrize(
    "soc, expected",
    [
        (50.0, NOMINAL),   # normal operation
        (95.0, NOMINAL),   # exactly 95 %: "exceeds" is not met
        (95.1, 0.0),       # just above the limit
        (100.0, 0.0),
    ],
)
def test_regen_sys_004_high_soc_limits_max_charge_torque_to_zero(soc, expected):
    """REGEN-SYS-004: While SOC exceeds 95 %, maxChargeTorque is limited to 0 Nm."""
    assert estimate_max_charge_torque(soc, 25.0, 25.0) == pytest.approx(expected)


# --- REGEN-SYS-009 -----------------------------------------------------------
def test_regen_sys_009_soc_rising_above_95_during_regen_sets_torque_to_zero_in_one_cycle():
    """REGEN-SYS-009: SOC rises above 95 % during regeneration -> availableRegenTorque
    is 0 Nm within 10 ms (one calculation cycle).

    Timing is checked as a cycle count at unit level: the output must be 0 Nm in the
    very first cycle after the SOC crosses 95 %, and one cycle is CYCLE_MS = 10 ms.
    Real-time behaviour belongs to the HIL test of the integrated system.
    """
    decel_demand, max_charge = 100.0, NOMINAL

    before = compute_regen_torque(decel_demand, max_charge, soc=94.9)
    assert before == pytest.approx(100.0)          # regeneration is active

    after = compute_regen_torque(decel_demand, max_charge, soc=95.1)  # next cycle
    assert after == 0.0
    assert CYCLE_MS <= 10.0


# --- REGEN-SYS-017 -----------------------------------------------------------
@pytest.mark.parametrize(
    "min_temp, expected",
    [
        (25.0, NOMINAL),    # above 5 degC: no derating
        (5.0, NOMINAL),     # start of derating range
        (-2.5, 75.0),       # middle of the linear range
        (-10.0, 0.0),       # end of derating range
        (-20.0, 0.0),       # below the range
    ],
)
def test_regen_sys_017_low_temperature_linearly_derates_max_charge_torque(min_temp, expected):
    """REGEN-SYS-017: derate linearly from 150 Nm at 5 degC to 0 Nm at -10 degC."""
    assert estimate_max_charge_torque(50.0, min_temp, 25.0) == pytest.approx(expected)


# --- REGEN-SYS-018 (same block, same function) -------------------------------
@pytest.mark.parametrize(
    "max_temp, expected",
    [(25.0, NOMINAL), (45.0, NOMINAL), (50.0, 75.0), (55.0, 0.0), (60.0, 0.0)],
)
def test_regen_sys_018_high_temperature_linearly_derates_max_charge_torque(max_temp, expected):
    """REGEN-SYS-018: derate linearly from 150 Nm at 45 degC to 0 Nm at 55 degC."""
    assert estimate_max_charge_torque(50.0, 25.0, max_temp) == pytest.approx(expected)


# --- REGEN-SYS-019 -----------------------------------------------------------
@pytest.mark.parametrize(
    "speed, expected",
    [
        (30.0, 100.0),   # above 5 km/h: unchanged
        (5.0, 100.0),    # value at 5 km/h
        (3.0, 50.0),     # middle of the ramp
        (1.0, 0.0),      # end of ramp
        (0.0, 0.0),      # standstill
    ],
)
def test_regen_sys_019_low_speed_ramps_regen_torque_linearly_to_zero(speed, expected):
    """REGEN-SYS-019: below 5 km/h ramp linearly from the value at 5 km/h to 0 Nm at 1 km/h."""
    assert apply_low_speed_ramp(100.0, speed) == pytest.approx(expected)


# --- REGEN-UNIT-001 (needed by SYS-009) --------------------------------------
@pytest.mark.parametrize(
    "decel, max_charge, soc, expected",
    [
        (100.0, 150.0, 50.0, 100.0),   # demand below limit
        (200.0, 150.0, 50.0, 150.0),   # limited by maxChargeTorque
        (100.0, 150.0, 96.0, 0.0),     # soc > 95
        (0.0, 150.0, 50.0, 0.0),       # no demand
        (-5.0, 150.0, 50.0, 0.0),
    ],
)
def test_regen_unit_001_compute_regen_torque(decel, max_charge, soc, expected):
    """REGEN-UNIT-001."""
    assert compute_regen_torque(decel, max_charge, soc) == pytest.approx(expected)
