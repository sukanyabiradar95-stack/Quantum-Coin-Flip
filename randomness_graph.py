
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
import matplotlib.pyplot as plt

# Create quantum circuit
qc = QuantumCircuit(1, 1)

# Apply H gate and measure
qc.h(0)
qc.measure(0, 0)

# Run 1000 shots
simulator = AerSimulator()
compiled = transpile(qc, simulator)
result = simulator.run(compiled, shots=1000).result()

# Get results
counts = result.get_counts()
print("Results:", counts)

# Create graph
labels = ['0', '1']
values = [counts.get('0', 0), counts.get('1', 0)]

plt.bar(labels, values)
plt.xlabel("Measurement Result")
plt.ylabel("Number of Occurrences")
plt.title("Quantum Coin Flip - 1000 Shots")
plt.savefig("randomness_graph.png")
plt.show()
