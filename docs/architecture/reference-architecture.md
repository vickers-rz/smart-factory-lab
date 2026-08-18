# Smart Factory Reference Architecture

## Layers

1. Physical process: optoelectronic assembly and inspection.
2. Deterministic control: state machine, PLC-equivalent logic, alarms, interlocks.
3. OT connectivity: OPC UA and MQTT gateway.
4. Edge runtime: filtering, buffering, local applications, local inference.
5. Industrial data: assets, telemetry, events, batches, recipes, and quality.
6. Twin and AI: state estimation, physics model, prediction, and optimization.
7. Agent: knowledge retrieval, diagnosis, planning, and governed tool calls.
8. Governance: identity, authorization, simulation checks, approval, audit, rollback.

## Separate data and control paths

Telemetry follows a broad read path from equipment to edge and analytical systems. Commands follow a narrow write path with explicit identity, allowed tools, bounded parameters, current-state validation, approval, and audit.

## Time scales

- Fast loop, microseconds to milliseconds: PLC, PID, servo, safety.
- Supervisory loop, milliseconds to seconds: estimator, optimizer, edge AI.
- Cognitive loop, seconds to minutes: LLM, diagnosis, planning, SOP assistance.

No higher loop may weaken the guarantees of a lower loop.
