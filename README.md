# Quantum Phase Estimation

Uses a simulated quantum computer to find a hidden phase.

<!-- demo:start -->
[![Watch the demo of Quantum Phase Estimation](https://sreechakra180.github.io/project-videos/quantum-phase-estimation/thumb.jpg)](https://sreechakra180.github.io/project-videos/quantum-phase-estimation/)

**[Watch the video](https://sreechakra180.github.io/project-videos/quantum-phase-estimation/)** (2:51, AI voice) · [Google Drive](https://drive.google.com/file/d/1bCP8bmCGO2JOsP-o5C6d9jFGmlMQT9b7/view) · **[MP4 file](https://sreechakra180.github.io/project-videos/quantum-phase-estimation/video.mp4)** · [Architecture](./ARCHITECTURE.md) · [Narration script](./DEMO_SCRIPT.md)

**Status:** Completed - correct result
<!-- demo:end -->

## The problem

Many quantum algorithms, for example for chemistry, need to measure the phase that an operation adds.

## What it does

- Three counting qubits
- Inverse Fourier transform
- 1,024 simulated runs
- Checks against the known answer

## How it works

```mermaid
flowchart LR
    n00["Counting qubits<br/>Three"]
    n10["T gate<br/>Adds the phase"]
    n20["Inverse QFT<br/>Turns phase into bits"]
    n30["Measurement<br/>Phase = 1/8"]
    n00 --> n10
    n10 --> n20
    n20 --> n30
```

| Part | Where | What it does |
|---|---|---|
| Program | `quantum_phase_expectation.py` | Circuit, simulation and check |

## Design decisions

- A gate with a known answer makes the result easy to check

## Run it

```
pip install qiskit qiskit-aer
python quantum_phase_expectation.py
```

## Built with

Python, Qiskit, Qiskit Aer

## Known limits

- Simulator without noise
- Three qubits can only show steps of 1/8
