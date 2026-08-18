# Smart Factory Lab

> Siemens-inspired smart manufacturing research, informed by NVIDIA's simulation stack and Tesla's data flywheel.

`smart-factory-lab` is a research repository and reference implementation for studying how a conventional manufacturing cell can evolve into a connected, observable, predictive, and safely AI-assisted production system.

The project uses an **optoelectronic assembly and inspection cell** as its persistent example. This connects the author's optoelectronics and manufacturing background with cloud infrastructure, industrial data, digital twins, and AI agents.

## Research thesis

The project combines three complementary industrial routes:

| Reference | What it contributes |
| --- | --- |
| Siemens | Automation, industrial IoT, edge-cloud integration, digital thread, digital twin, and industrial operations |
| NVIDIA | Accelerated simulation, OpenUSD/Omniverse, synthetic data, robotics infrastructure, and world-model research |
| Tesla | High-value data collection, hard-case mining, continuous evaluation, shadow mode, deployment, and feedback |

The synthesis is:

```text
Siemens industrial foundation
          +
NVIDIA simulation intelligence
          +
Tesla data flywheel
          =
Trustworthy adaptive manufacturing research
```

## Reference architecture

```text
Human / Business Goal
          |
Industrial Copilot / Agent        slow cognitive loop
          |
Policy / Approval / Audit
          |
Planner / Optimizer               supervisory loop
          |
Digital Twin + Industrial AI
          |
Industrial Data Platform
          |
Edge Gateway (OPC UA / MQTT)
          |
PLC / Safety / Deterministic Control
          |
Optoelectronic Manufacturing Cell
```

An LLM is never treated as a real-time or safety controller. Proposed actions must pass authorization, bounded parameter checks, simulation where appropriate, human approval, and audit.

## Current status

**V0 — Research foundation**

- Project charter and non-goals
- Siemens, NVIDIA, and Tesla research tracks
- Cross-vendor capability comparison
- Cloud-edge-device reference architecture
- Digital Twin versus World Model definitions
- Initial optoelectronic cell state model and tests
- Versioned development roadmap

## Repository map

```text
docs/
  vision/          purpose, scope, and personal direction
  research/        Siemens, NVIDIA, Tesla, and comparative reports
  architecture/    reference architecture and conceptual boundaries
  roadmap/         implementation and learning milestones
  decisions/       architecture decision records
src/               reference implementation
tests/             executable acceptance checks
```

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
pytest
smart-factory-demo
```

## Roadmap

1. V0 — Research foundation
2. V1 — Observable virtual optoelectronic cell
3. V2 — Industrial edge and resilient telemetry
4. V3 — Operational digital twin
5. V4 — Industrial AI and model lifecycle
6. V5 — Tesla-inspired data engine and shadow mode
7. V6 — NVIDIA-inspired simulation and synthetic data
8. V7 — Trustworthy industrial copilot
9. V8 — Hybrid physics and learned dynamics research

See [the detailed milestones](docs/roadmap/milestones.md).

## Non-goals

This repository does not claim to be Siemens Xcelerator, an industrial AI operating system, a safety-certified controller, or a production-ready world model. It reproduces architectural capabilities using open interfaces and small, auditable implementations.

## License

Apache-2.0. See [LICENSE](LICENSE).
