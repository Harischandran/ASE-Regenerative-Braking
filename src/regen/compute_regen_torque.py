"""ComputeRegenTorque (logical block) - REGEN-UNIT-001, REGEN-SYS-009, REGEN-SYS-019."""

CYCLE_MS = 10.0  # Domain ECU calculation cycle (REGEN-SYS-009 allows one cycle: 10 ms)


def compute_regen_torque(decel_demand, max_charge_torque, soc):
    """REGEN-UNIT-001: return 0.0 if soc > 95.0 or decel_demand <= 0.0,
    otherwise min(decel_demand, max_charge_torque)."""
    if soc > 95.0 or decel_demand <= 0.0:
        return 0.0
    return min(decel_demand, max_charge_torque)


def apply_low_speed_ramp(available_regen_torque, speed_kmh):
    """REGEN-SYS-019: below 5 km/h, ramp availableRegenTorque linearly from its
    value at 5 km/h down to 0 Nm at 1 km/h.

    available_regen_torque is the value the block would output at 5 km/h.
    """
    if speed_kmh >= 5.0:
        return available_regen_torque
    if speed_kmh <= 1.0:
        return 0.0
    return available_regen_torque * (speed_kmh - 1.0) / (5.0 - 1.0)
