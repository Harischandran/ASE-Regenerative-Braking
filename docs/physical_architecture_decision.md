# Regenerative Braking System – Architecture Trade Study

## 1. Trade Study Matrix (Options A, B, and C)

Each option is scored from **1 (poor)** to **5 (excellent)** across five criteria whose weights sum to **100%**.

| Criterion | Weight | Option A: VCU-Centric | Option B: Brake-Controller Centric | Option C: Domain-Consolidated (Zonal) |
|---|---:|---:|---:|---:|
| End-to-End Latency | 30% | 4 (1.20) | 3 (0.90) | **5 (1.50)** |
| Safety & Fault Isolation (ASIL) | 25% | 3 (0.75) | **5 (1.25)** | 4 (1.00) |
| Wiring & Hardware Cost | 20% | 4 (0.80) | 3 (0.60) | **5 (1.00)** |
| Software Integration Complexity | 15% | **4 (0.60)** | 3 (0.45) | 2 (0.30) |
| Scalability & Future ADAS Readiness | 10% | 3 (0.30) | 2 (0.20) | **5 (0.50)** |
| **Weighted Total Score** | **100%** | **3.65** | **3.40** | **4.30** |

### Winner: Option C – Domain-Consolidated (Zonal)

Option C achieves the highest weighted score of **4.30/5.00**.

Running `InterpretPedals`, `ComputeRegenTorque`, and `BlendWithFrictionBrake` on the same `VehicleMotionDomainECU` removes additional communication bus hops and eliminates the need for a separate physical ECU.

---

## 2. Sensitivity Analysis

To verify that the decision is robust and does not depend on a single weighting assumption, two alternative weighting scenarios were evaluated.

### Scenario 1: Increased Safety Weight

- Safety weight increased from 25% to 45%.
- Latency weight reduced to 15%.
- Wiring and hardware cost weight reduced to 15%.

| Option | Weighted Score |
|---|---:|
| Option A | 3.55 |
| Option B | 3.85 |
| **Option C** | **4.15** |

**Result:** Option C remains the winner.

### Scenario 2: Increased Software Complexity Weight

- Software integration complexity weight doubled from 15% to 30%.
- Latency weight reduced to 15%.

| Option | Weighted Score |
|---|---:|
| **Option A** | **3.65** |
| Option B | 3.40 |
| **Option C** | **3.85** |

**Result:** Option C remains the winner, leading Option A by **0.20 points**.

### Sensitivity Analysis Conclusion

Option C remains the top-ranked architecture even when safety or software integration complexity receives significantly greater weighting.

This demonstrates that the selected architecture is relatively robust against changes in evaluation priorities.

---

## 3. End-to-End Latency Analysis

### Critical Requirement

The critical deceleration path is:

**Pedal Lift-Off / Brake Input → Motor Torque Response**

Target end-to-end latency:

**≤ 50 ms**

### Latency Breakdown

| Step | Component / Operation | Estimated Latency |
|---|---|---:|
| 1 | `PedalSensorUnit` sampling and conversion | 2.0 ms |
| 2 | CAN-FD: `PedalPositionMsg` transmission | 1.5 ms |
| 3 | `VehicleMotionDomainECU` execution: `InterpretPedals` → `ComputeRegenTorque` → `BlendWithFrictionBrake` | 5.0 ms |
| 4 | Ethernet/CAN-FD: `MotorTorqueCmd` transmission | 1.0 ms |
| 5 | `InverterMCU`: `RequestMotorTorque` and current-loop torque build-up | 8.0 ms |
| | **Total Estimated Latency** | **17.5 ms** |

The internal shared-memory transfer is estimated at approximately **0.1 ms** and is included within the ECU execution budget.

### Total Latency Calculation

\[
T_{\text{total}} = 2.0 + 1.5 + 5.0 + 1.0 + 8.0
\]

\[
\boxed{T_{\text{total}} = 17.5\text{ ms}}
\]

### Latency Margin

\[
T_{\text{margin}} = 50 - 17.5
\]

\[
\boxed{T_{\text{margin}} = 32.5\text{ ms}}
\]

**Result:** The estimated latency of 17.5 ms is comfortably within the 50 ms target, leaving a 32.5 ms margin.

---

## 4. Architecture Decision Record (ADR-001)

### Title

Selection of Domain-Consolidated Physical Architecture (Option C) for Regenerative Braking.

### Status

**Accepted**

### Context

Regenerative braking requires fast and coordinated torque calculation and friction-brake blending across multiple vehicle components:

- Pedal sensors
- Battery Management System (BMS)
- Electric drive and inverter
- Friction braking system

The architecture must minimize end-to-end latency while maintaining functional safety, fault isolation, hardware efficiency, and scalability for future Advanced Driver Assistance Systems (ADAS).

### Decision

Adopt **Option C – Domain-Consolidated (Zonal) Physical Architecture**.

The following functions will be allocated to a single `VehicleMotionDomainECU`:

- `InterpretPedals`
- `ComputeRegenTorque`
- `BlendWithFrictionBrake`

The following functions remain on dedicated controllers:

- `EstimateBatteryLimits` → BMS
- `RequestMotorTorque` → InverterMCU

The controllers will communicate through CAN-FD and/or Automotive Ethernet.

### Consequences

#### Positive Consequences

- Achieves an estimated end-to-end latency of **17.5 ms**.
- Eliminates the need for a separate physical ECU.
- Reduces wiring harness complexity and weight.
- Reduces communication bus hops.
- Enables faster coordination between regenerative and friction braking.
- Prepares the platform for centralized ADAS and vehicle-motion control.

#### Negative Consequences and Mitigation

**Challenge:** Increased software partitioning and integration complexity on the `VehicleMotionDomainECU`.

**Mitigation:**

- Use an ASIL-D-capable hypervisor.
- Implement AUTOSAR memory partitioning.
- Ensure appropriate freedom-from-interference mechanisms.
- Validate task scheduling, execution timing, and fault containment.
- Perform appropriate functional safety verification and validation.

---

## 5. Final Recommendation

Based on the weighted trade study, sensitivity analysis, and estimated end-to-end latency, **Option C – Domain-Consolidated (Zonal) Architecture** is the recommended architecture for the regenerative braking system.

It achieves the highest weighted score of **4.30/5.00** and an estimated end-to-end response time of **17.5 ms**, meeting the 50 ms target with a 32.5 ms margin.

The architecture provides a favorable balance between response time, hardware cost, scalability, and future vehicle-motion integration.

**Final Decision: Adopt Option C.**
