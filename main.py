from qiskit import QuantumCircuit
from quantum_visualizer import QuantumVisualizer

# Instantiate the Quantum Visualizer
qv = QuantumVisualizer()

# Bell States:
# |Φ+⟩ = (|00⟩ + |11⟩)/√2
qc_phi_plus = QuantumCircuit(2, 2)
qc_phi_plus.h(0) 
qc_phi_plus.cx(0, 1) 
qc_phi_plus.measure([0,1], [0,1])
qv.add_circuit("Bell State Phi Plus", qc_phi_plus, "Should see ~50% |00⟩ and ~50% |11⟩")

# |Ψ+⟩ = (|01⟩ + |10⟩)/√2
qc_psi_plus = QuantumCircuit(2, 2)
qc_psi_plus.x(1)
qc_psi_plus.h(0)
qc_psi_plus.cx(0, 1)
qc_psi_plus.measure([0,1], [0,1])
qv.add_circuit("Bell State Psi Plus", qc_psi_plus, "Should see ~50% |01⟩ and ~50% |10⟩")        

# |Φ-⟩ = (|00⟩ - |11⟩)/√2
qc_phi_minus = QuantumCircuit(2, 2)
qc_phi_minus.h(0)
qc_phi_minus.cx(0, 1) 
qc_phi_minus.z(0)
qc_phi_minus.measure([0,1], [0,1])
qv.add_circuit("Bell State Phi Minus", qc_phi_minus, "Should see ~50% |00⟩ and ~50% |11⟩ with a phase shift")

# |Ψ-⟩ = (|01⟩ - |10⟩)/√2
qc_psi_minus = QuantumCircuit(2, 2)
qc_psi_minus.x(1) 
qc_psi_minus.h(0)
qc_psi_minus.cx(0, 1)
qc_psi_minus.z(0)
qc_psi_minus.measure([0,1], [0,1])
qv.add_circuit("Bell State Psi Minus", qc_psi_minus, "Should see ~50% |01⟩ and ~50% |10⟩ with a phase shift")

# Greenberger-Horne-Zeilinger (GHZ) State:
# |GHZ⟩ = (|000⟩ + |111⟩)/√2
qc_ghz = QuantumCircuit(3)
qc_ghz.h(0)
qc_ghz.cx(0, 1)
qc_ghz.cx(0, 2)
qc_ghz.measure_all()
qv.add_circuit("GHZ State", qc_ghz, "Should see ~50% |000⟩ and ~50% |111⟩")

for circuit in qv.circuits:
    counts = qv.run_and_plot(circuit)
    print(f"{circuit} counts: {counts}\n")