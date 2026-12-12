
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# Create a circuit with 4 qubits and 4 classical bits
qc = QuantumCircuit(4, 4)

# Apply Hadamard gate to all 4 qubits
qc.h([0, 1, 2, 3])

# Measure all qubits
qc.measure([0, 1, 2, 3], [0, 1, 2, 3])

# Create simulator
simulator = AerSimulator()

# Run the circuit
compiled = transpile(qc, simulator)
result = simulator.run(compiled, shots=1000).result()

# Display results
counts = result.get_counts()
print("Random 4-bit numbers:", counts)
print("\nDecimal conversions:")

for bitstring, count in counts.items():
    decimal = int(bitstring, 2)
    print(bitstring, "=", decimal, "Count:", count)
