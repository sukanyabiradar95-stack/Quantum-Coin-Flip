from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# Create a quantum circuit
qc = QuantumCircuit(1, 1)

# Apply Hadamard gate
qc.h(0)

# Measure the qubit
qc.measure(0, 0)

# Create simulator
simulator = AerSimulator()

# Run the circuit
compiled = transpile(qc, simulator)
result = simulator.run(compiled, shots=1000).result()

# Display the result
counts = result.get_counts()
print("Quantum Coin Flip Result:", counts)
