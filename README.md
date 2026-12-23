## Requirements Coverage Summary (`REGEN`)

| Level | Target Element | Count | Requirement IDs |
| :--- | :--- | :---: | :--- |
| STK | Driver (Primary) | 5 | REGEN-STK-001 to 005 |
| STK | Service Technician | 1 | REGEN-STK-006 |
| STK | OEM Vehicle Engineering | 1 | REGEN-STK-007 |
| STK | Regulatory Authority | 1 | REGEN-STK-008 |
| STK | Passengers | 1 | REGEN-STK-009 |
| STK | Brake System Supplier | 1 | REGEN-STK-010 |
| STK | Battery Supplier | 1 | REGEN-STK-011 |
| STK | Motor and Inverter Supplier | 1 | REGEN-STK-012 |
| STK | Environment and Society | 1 | REGEN-STK-013 |
| SYS | InterpretPedals | 5 | 001, 002, 003, 015, 016 |
| SYS | EstimateBatteryLimits | 5 | 004, 005, 006, 017, 018 |
| SYS | ComputeRegenTorque | 5 | 007, 008, 009, 019, 020 |
| SYS | BlendwithFrictionBrake | 6 | 010, 011, 012, 021, 022, 030 |
| SYS | RequestMotorTorque | 6 | 013, 014, 023, 024, 025, 031 |
| SYS | End-to-End Performance | 1 | REGEN-SYS-026 |
| SYS | Energy Recovery Performance | 1 | REGEN-SYS-027 |
| SYS | System Diagnostics | 1 | REGEN-SYS-028 |
| SYS | Braking Safety | 1 | REGEN-SYS-029 |
| HW/SW | PedalSensorUnit | 3 | HW-001, HW-002, HW-005 |
| HW/SW | VehicleMotionDomainECU | 3 | SW-001, SW-002, SW-003 |
| HW/SW | BMS | 3 | SW-004, SW-005, SW-007 |
| HW/SW | InverterMCU | 3 | HW-003, SW-006, HW-006 |
| HW/SW | FrictionBrakeActuator | 3 | HW-004, HW-007, SW-008 |
| UNIT | VehicleMotionDomainECU Python Functions | 3 | REGEN-UNIT-001 to 003 |
| **Total** | **Full System and Vertical Slice** | **62** | |

## Coverage Status

- Stakeholder requirements: 13
- System requirements: 31
- Hardware requirements: 7
- Software requirements: 8
- Unit requirements: 3
- Test cases: 38, linked to REGEN-SYS-004, -006, -009, -017 and -019
- All nine Practical 1 stakeholder groups covered.
- All five logical blocks meet the minimum requirement count.
- All five physical components meet the minimum requirement count.
- StrictDoc 0.31.0 HTML export successful.
- Gaphor model synchronized with StrictDoc (62 requirements).
- Cross-review with the partner group: pending.

## Tests
- `docs/regen_tests.sdoc`: 38 test cases (equivalence classes, boundary values, pairwise) linked to REGEN-SYS-004, -006, -009, -017 and -019.
- `src/` and `tests/`: Python implementation and pytest tests for the slice. Run `python -m pytest`.