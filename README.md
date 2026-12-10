## Requirements Coverage Summary (`REGEN`)

| Level | Target Element | Count | Requirement IDs |
| :--- | :--- | :---: | :--- |
| **Stakeholder (`STK`)** | Driver (Primary) | 5 | `REGEN-STK-001` .. `REGEN-STK-005` |
| **Stakeholder (`STK`)** | Service Technician | 1 | `REGEN-STK-006` |
| **Stakeholder (`STK`)** | OEM Vehicle Engineering | 1 | `REGEN-STK-007` |
| **Stakeholder (`STK`)** | Regulatory Authority | 1 | `REGEN-STK-008` |
| **System (`SYS`)** | `InterpretPedals` | 5 | `REGEN-SYS-001` .. `REGEN-SYS-003`, `REGEN-SYS-015` .. `REGEN-SYS-016` |
| **System (`SYS`)** | `EstimateBatteryLimits` | 5 | `REGEN-SYS-004` .. `REGEN-SYS-006`, `REGEN-SYS-017` .. `REGEN-SYS-018` |
| **System (`SYS`)** | `ComputeRegenTorque` | 5 | `REGEN-SYS-007` .. `REGEN-SYS-009`, `REGEN-SYS-019` .. `REGEN-SYS-020` |
| **System (`SYS`)** | `BlendwithFrictionBrake` | 5 | `REGEN-SYS-010` .. `REGEN-SYS-012`, `REGEN-SYS-021` .. `REGEN-SYS-022` |
| **System (`SYS`)** | `RequestMotorTorque` | 5 | `REGEN-SYS-013` .. `REGEN-SYS-014`, `REGEN-SYS-023` .. `REGEN-SYS-025` |
| **System (`SYS`)** | End-to-End Deceleration Budget | 1 | `REGEN-SYS-026` |
| **Component (`SW`/`HW`)** | `PedalSensorUnit` | 3 | `REGEN-HW-001` .. `REGEN-HW-002`, `REGEN-HW-005` |
| **Component (`SW`/`HW`)** | `VehicleMotionDomainECU` | 3 | `REGEN-SW-001` .. `REGEN-SW-003` |
| **Component (`SW`/`HW`)** | `BMS` | 3 | `REGEN-SW-004` .. `REGEN-SW-005`, `REGEN-SW-007` |
| **Component (`SW`/`HW`)** | `InverterMCU` | 3 | `REGEN-HW-003`, `REGEN-SW-006`, `REGEN-HW-006` |
| **Component (`SW`/`HW`)** | `FrictionBrakeActuator` | 3 | `REGEN-HW-004`, `REGEN-HW-007`, `REGEN-SW-008` |
| **Unit (`UNIT`)** | `VehicleMotionDomainECU` Python Functions | 3 | `REGEN-UNIT-001` .. `REGEN-UNIT-003` |
| **Total** | **Full System & Vertical Slice** | **52** | **100% Parent-Linked (0 Orphans)** |