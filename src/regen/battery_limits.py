"""EstimateBatteryLimits (logical block) - REGEN-SYS-004, -017, -018."""

NOMINAL_MAX_CHARGE_TORQUE_NM = 150.0  # maximum regenerative torque, REGEN-SYS-001
SOC_LIMIT_PCT = 95.0


def estimate_max_charge_torque(
    soc,
    min_cell_temp_c,
    max_cell_temp_c,
    nominal_max=NOMINAL_MAX_CHARGE_TORQUE_NM,
):
    """Return maxChargeTorque in Nm.

    REGEN-SYS-004: soc > 95 %  -> 0 Nm.
    REGEN-SYS-017: min cell temp < 5 degC -> linear from nominal_max at 5 degC to 0 Nm at -10 degC.
    REGEN-SYS-018: max cell temp > 45 degC -> linear from nominal_max at 45 degC to 0 Nm at 55 degC.
    When several limits apply, the smallest one wins.
    """
    if soc > SOC_LIMIT_PCT:
        return 0.0

    limit = nominal_max

    if min_cell_temp_c < 5.0:
        cold = nominal_max * (min_cell_temp_c - (-10.0)) / (5.0 - (-10.0))
        limit = min(limit, cold)

    if max_cell_temp_c > 45.0:
        hot = nominal_max * (55.0 - max_cell_temp_c) / (55.0 - 45.0)
        limit = min(limit, hot)

    return max(limit, 0.0)
