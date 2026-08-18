# ADR-0003: Preserve the AI and Control Boundary

Status: Accepted

## Decision

LLMs and learned models cannot directly issue unrestricted control commands. Deterministic control and safety remain authoritative.

## Required path

```text
Agent proposal
→ identity and authorization
→ allowlisted tool
→ parameter bounds
→ current-state validation
→ simulation or policy check
→ human approval when required
→ controlled interface
→ audit and rollback record
```

## Consequence

The project evaluates not only model intelligence but also whether an action is attributable, bounded, reversible, and safe under component failure.
