# Digital Twin, World Model, and Agent

## Digital Twin

A digital twin is an identifiable representation of a physical asset or process connected to lifecycle or operational data. It may contain explicit equations, discrete logic, parameters, geometry, history, and synchronization rules.

## Learned World Model

A learned world model estimates state transition dynamics, typically conditioned on the current state and an action:

```text
next_state_distribution = F(current_state, action, context)
```

Planning additionally requires multi-step rollout, counterfactual comparison, uncertainty handling, and a way to evaluate outcomes.

## LLM / Agent

An LLM can interpret intent, retrieve knowledge, call models and tools, and explain results. Calling a simulator does not mean that the LLM internalized the simulator's physics.

## Project progression

```text
Descriptive twin
  → diagnostic twin
  → predictive twin
  → prescriptive twin
  → physics + learned residual
  → action-conditioned learned dynamics
```

The repository will use the narrowest accurate term for every implemented capability.
