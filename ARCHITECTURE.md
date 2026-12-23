# Architecture: Quantum Phase Estimation

## Overview

Many quantum algorithms, for example for chemistry, need to measure the phase that an operation adds. Uses a simulated quantum computer to find a hidden phase.

## Diagram

```mermaid
flowchart LR
  n0["Counting qubits<br/><small>Three</small>"]
  n1["T gate<br/><small>Adds the phase</small>"]
  n2["Inverse QFT<br/><small>Turns phase into bits</small>"]
  n3["Measurement<br/><small>Phase = 1/8</small>"]
  n0 --> n1
  n1 --> n2
  n2 --> n3
```

## Components

| Component | Location | Responsibility |
|---|---|---|
| Program | `quantum_phase_expectation.py` | Circuit, simulation and check |

## Data flow

1. Prepare the qubits
2. Apply the T gate many times
3. Apply the inverse transform
4. Measure

## Key design decisions

- A gate with a known answer makes the result easy to check

## Limitations and current status

**Status:** Completed - correct result

- Simulator without noise
- Three qubits can only show steps of 1/8
- With three measuring qubits, only multiples of 1/8 can be shown. A phase of 0.3 is read as 0.25
