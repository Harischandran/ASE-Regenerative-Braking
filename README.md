## Requirements Coverage Summary (`REGEN`)

| Level | Target Element | Count | Requirement IDs |
| :--- | :--- | :---: | :--- |
| **Stakeholder (`STK`)** | Driver | 3 | `REGEN-STK-001` .. `REGEN-STK-003` |
| **System (`SYS`)** | `InterpretPedals` | 3 | `REGEN-SYS-001` .. `REGEN-SYS-003` |
| **System (`SYS`)** | `EstimateBatteryLimits` | 3 | `REGEN-SYS-004` .. `REGEN-SYS-006` |
| **System (`SYS`)** | `ComputeRegenTorque` | 3 | `REGEN-SYS-007` .. `REGEN-SYS-009` |
| **System (`SYS`)** | `BlendwithFrictionBrake` | 3 | `REGEN-SYS-010` .. `REGEN-SYS-012` |
| **System (`SYS`)** | `RequestMotorTorque` | 2 | `REGEN-SYS-013` .. `REGEN-SYS-014` |
| **Component (`SW`/`HW`)** | `PedalSensorUnit` | 2 | `REGEN-HW-001` .. `REGEN-HW-002` |
| **Component (`SW`/`HW`)** | `VehicleMotionDomainECU` | 3 | `REGEN-SW-001` .. `REGEN-SW-003` |
| **Component (`SW`/`HW`)** | `BMS` | 2 | `REGEN-SW-004` .. `REGEN-SW-005` |
| **Component (`SW`/`HW`)** | `InverterMCU` | 2 | `REGEN-HW-003`, `REGEN-SW-006` |
| **Component (`SW`/`HW`)** | `FrictionBrakeActuator` | 1 | `REGEN-HW-004` |
| **Unit (`UNIT`)** | `VehicleMotionDomainECU` Python Functions | 3 | `REGEN-UNIT-001` .. `REGEN-UNIT-003` |
| **Total** | **End-to-End Vertical Slice** | **30** | **100% Parent-Linked (0 Orphans)** |