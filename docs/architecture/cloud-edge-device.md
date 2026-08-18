# Cloud, Edge, and Device Responsibilities

| Device / OT | Edge | Cloud / central platform |
| --- | --- | --- |
| deterministic control | protocol conversion | long-term storage |
| safety interlocks | store-and-forward | cross-cell analysis |
| raw sensor acquisition | filtering and aggregation | training and experiment tracking |
| actuator commands | low-latency inference | fleet management |
| machine state | local alarms and apps | model and application distribution |

## Failure principle

The manufacturing cell must remain safe when edge analytics, cloud connectivity, or the LLM is unavailable. The edge should continue essential collection and bounded local functions when disconnected. Recovery must preserve ordering, identity, quality flags, and idempotency where required.

## Data placement questions

Every data type should declare latency, retention, bandwidth, sovereignty, confidentiality, and recovery requirements. “Send everything to the cloud” and “keep everything at the edge” are both rejected as default strategies.
