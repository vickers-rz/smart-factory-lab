# ADR-0002: Start as a Modular Monolith

Status: Accepted

## Decision

Start with one Python package and local process boundaries. Introduce independent services only when deployment, scaling, ownership, or fault isolation requires them.

## Rationale

The early risk is misunderstanding the industrial model, not insufficient distributed-system complexity. A modular monolith makes behavior easier to test and revise.
