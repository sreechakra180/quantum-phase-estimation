# QuantumPhaseEstimator - Qiskit Quantum Simulator

A quantum phase estimation circuit simulator built with Qiskit, implementing the inverse Quantum Fourier Transform (QFT) and testing eigenstate phase measurements.

# Overview
Simulating quantum algorithms on classical hardware is critical to verifying circuit gates before running them on expensive quantum processors. `QuantumPhaseEstimator` implements a phase estimation simulation. Built in Python using Qiskit and AerSimulator, it constructs quantum circuits, prepares counting and state qubits, applies the inverse Quantum Fourier Transform (QFT), and runs measurements, validating quantum algorithm mechanics.

# Core Engineering Highlights
* **Inverse QFT Implementation**: Implements the inverse Quantum Fourier Transform using swap gates, Hadamard gates, and controlled phase rotations.
* **Eigenstate Preparation**: Prepares data qubits in specific states (e.g. |1> for T gates) to test phase measurements.
* **Qiskit Circuit Builder**: Configures quantum circuits with counting qubits, data qubits, and classical measurement registers.
* **AerSimulator Aer Runner**: Compiles and simulates circuits on local CPU simulators, extracting measurement statistics.

# System Architecture
```mermaid
graph TD
    Qubits[Counting & State Qubits] --> |Hadamard Gates| Superposition[Superposition State]
    Superposition --> |Controlled Unitary Gates| Phase[Phase Encoding]
    Phase --> |Inverse QFT Module| IQFT[Inverse QFT Qubits]
    IQFT --> |Measurement| Register[Classical Registers]
    Register --> |Aer Simulator| Stats[Measurement Probabilities]
```
* **Circuit Preparer**: Sets up qubits in superposition.
* **Phase Encoder**: Encodes phase targets using controlled unitary rotations.
* **IQFT Module**: Applies QFT phase rotations.
* **Simulator Core**: AerSimulator computing measurement outcomes.

# Tech Stack & Engineering Rationale
* **Python** -> Standard programming interface for quantum computing.
* **Qiskit** -> IBM's open-source SDK for designing and running quantum circuits.
* **AerSimulator** -> High-performance classical simulator for quantum states.

# Engineering Challenges Solved
* **Qubit Ordering in IQFT Swap Gates**: Qiskit index mapping is little-endian, which reverses qubit order during measurements. The simulation solves this by implementing custom swap gates in the inverse QFT function, matching classical math specifications and preventing incorrect measurements.

# Future Expansion
* **Shor's Algorithm Integration**: Expand the IQFT module to simulate modular exponentiation for Shor's factoring.
* **Quantum Noise Simulation**: Add noise profiles to the AerSimulator to simulate physical quantum hardware environments.

# Developer Notes
This simulator was designed to explore quantum algorithm design, focusing on coordinate indexing and phase measurements in QFT circuits.
