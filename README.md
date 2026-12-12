# Quantum Coin Flip and Random Number Generator

## 1. About the Project

This is my beginner-level quantum computing project. In this project, I used Python and Qiskit to create a quantum coin flip and a random number generator.

First, I created a simple circuit using one qubit to generate either 0 or 1. Later, I extended it to four qubits to generate 4-bit random numbers.

Through this project, I learned how quantum circuits work and how the Hadamard gate is used to create superposition.

## 2. Problem Statement

In normal programming, we use different methods to generate random numbers. In this project, I wanted to understand how quantum computing can be used to generate random outcomes using qubits and measurement.

## 3. Objectives

- To understand the basics of quantum computing.
- To learn about qubits and superposition.
- To understand how the Hadamard gate works.
- To create a quantum coin flip.
- To generate random binary numbers.
- To convert binary numbers into decimal numbers.
- To display the results using a graph.

## 4. Tools and Technologies Used

- Python
- Qiskit
- Qiskit Aer Simulator
- Matplotlib
- Visual Studio Code

## 5. Project Implementation

I divided my project into three parts.

### Part 1: Quantum Coin Flip

First, I created a quantum circuit with one qubit and one classical bit.

I applied the Hadamard (H) gate to the qubit and measured it. The result was either 0 or 1.

I ran the circuit for 1,000 shots to check how many times each result appeared.

### Part 2: Randomness Graph

In the second part, I used Matplotlib to create a bar graph.

The graph shows how many times 0 and 1 appeared during the 1,000 executions. The results were close to 50-50.

### Part 3: Multi-bit Random Number Generator

In the final part, I created a circuit using four qubits and four classical bits.

I applied the Hadamard gate to all four qubits and measured them.

This generated 4-bit binary numbers. There are 16 possible combinations using four bits, from 0000 to 1111.

I also added Python code to convert these binary numbers into decimal numbers from 0 to 15.

## 6. Project Files

| File Name | Description |
|---|---|
| `coin_flip.py` | Generates 0 or 1 using a quantum circuit. |
| `randomness_graph.py` | Creates a graph of the results. |
| `randomness_graph.png` | Saved image of the graph. |
| `multi_bit_generator.py` | Generates 4-bit numbers and converts them into decimal values. |

## 7. How to Run the Project

First, install the required libraries:

```bash
pip install qiskit qiskit-aer matplotlib
```

Run the first program:

```bash
python coin_flip.py
```

Run the graph program:

```bash
python randomness_graph.py
```

Run the multi-bit generator:

```bash
python multi_bit_generator.py
```

## 8. Results

After running the programs, I observed the following results:

- The coin flip program generated both 0 and 1.
- The results were approximately balanced over 1,000 shots.
- The graph displayed the number of times each result appeared.
- The four-qubit circuit generated all 16 possible combinations.
- The binary numbers were successfully converted into decimal numbers from 0 to 15.

## 9. Target Users

- Students who are learning quantum computing.
- Beginners who want to understand quantum circuits.
- People interested in learning basic quantum programming.

## 10. What I Learned

While doing this project, I learned how to create a quantum circuit using Qiskit.

I understood the basic concepts of qubits, superposition, the Hadamard gate, and measurement.

I also learned how to run a quantum circuit using a simulator, display results using a graph, and convert binary numbers into decimal numbers.

## 11. Limitations

This project uses the Qiskit Aer simulator on a normal computer. I have not used a physical quantum computer for this implementation.

## 12. Conclusion

This project helped me understand the basic concepts of quantum computing through practical implementation. I started with a simple quantum coin flip and then extended it to a four-qubit random number generator.

By completing this project, I gained practical knowledge of Qiskit, quantum circuits, superposition, measurement, and random number generation.