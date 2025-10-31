from qiskit import QuantumCircuit 
from qiskit_aer import Aer 
from qiskit.visualization import plot_histogram 
import matplotlib.pyplot as plt 
# Step 1: Create a quantum circuit with 2 qubits and 2 classical bits 
qc = QuantumCircuit(2, 2) 
# Step 2: Apply Hadamard gate to the first qubit (q0) 
qc.h(0) 
# Step 3: Apply CNOT gate with q0 as control and q1 as target 
qc.cx(0, 1) 
# Step 4: Measure both qubits 
qc.measure([0, 1], [0, 1]) 
# Step 5: Simulate the circuit using Aer simulator (1000 shots) 
simulator = Aer.get_backend('aer_simulator') 
job = simulator.run(qc, shots=1000) 
result = job.result() 
# Step 6: Get measurement counts 
counts = result.get_counts() 
print("Measurement Results:", counts) 
fig = plot_histogram(counts) 
plt.show()   
# Step 8: Draw the circuit diagram 
qc.draw('mpl')