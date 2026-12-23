from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from math import pi

def inverse_qft(circ, qubits):
    """Apply the inverse Quantum Fourier Transform on the given qubits."""
    n = len(qubits)
    # Swap qubits to reverse the order
    for i in range(n // 2):
        circ.swap(qubits[i], qubits[n - i - 1])
    # Undo the phases of the lower qubits first, then apply the Hadamard gate
    for j in range(n):
        for k in range(j):
            circ.cp(-pi / float(2 ** (j - k)), qubits[k], qubits[j])
        circ.h(qubits[j])

# Number of counting (phase estimation) qubits
num_count = 3
# One additional qubit for holding the eigenstate
num_state = 1

# Create a quantum circuit with (num_count + num_state) qubits and num_count classical bits.
qc = QuantumCircuit(num_count + num_state, num_count)

# Step 1: Prepare the counting qubits in superposition.
for q in range(num_count):
    qc.h(q)

# Step 2: Prepare the data qubit in an eigenstate.
# For the T gate, choose the |1⟩ state so that U|1⟩ = exp(iπ/4)|1⟩.
data_qubit = num_count  # The last qubit is the data qubit.
qc.x(data_qubit)

# Step 3: Apply controlled-U operations.
# We simulate the controlled application of the T gate (phase shift by π/4).
angle = pi / 4
for j in range(num_count):
    repetitions = 2 ** j
    qc.cp(angle * repetitions, j, data_qubit)

# Step 4: Apply the inverse Quantum Fourier Transform (inverse QFT).
inverse_qft(qc, list(range(num_count)))

# Step 5: Measure the counting qubits.
qc.measure(range(num_count), list(range(num_count)))

# Optional: Display the circuit.
print(qc.draw(output='text'))

# Initialize the Aer simulator.
simulator = AerSimulator()

# Transpile the circuit for the simulator backend.
t_qc = transpile(qc, simulator)

# Execute the circuit directly using the simulator's run method.
result = simulator.run(t_qc, shots=1024).result()
counts = result.get_counts()

print("Measurement results (counts):")
print(counts)

best = max(counts, key=counts.get)
print(f"Most common result: {best}  ->  phase = {int(best, 2)}/{2 ** num_count}  (expected 1/8 for the T gate)")
