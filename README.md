
TITLE
Quantum Computing for CO₂ Bond Angle Driven Electronic Structure and Carbon Activation
Research Workflow
Step 1: CO₂ Geometry Construction
Generate CO₂ molecular structures for multiple O-C-O bond angles while maintaining a fixed C-O bond length of 1.16 Å.
Bond Angles Investigated
180° 170° 160° 150° 140°
Output
Angle dependent CO₂ geometries
↓
Step 2: Hartree-Fock Electronic Structure Calculation
Perform Restricted Hartree-Fock calculations using the STO-3G basis set for each molecular geometry.
Output
Total Hartree-Fock Energy
Molecular Orbital Energies
Occupied Molecular Orbitals
Virtual Molecular Orbitals
↓
Step 3: HOMO-LUMO Analysis
Extract:
HOMO Energy
LUMO Energy
HOMO-LUMO Gap
for each molecular geometry.
Output
Electronic structure descriptors related to molecular reactivity.
↓
Step 4: Correlation and Gap Reduction Analysis
Evaluate the relationship between bond angle variation and HOMO-LUMO gap.
Obtained Results
Gap at 180° = 0.723757 Ha
Gap at 140° = 0.605863 Ha
Gap Reduction = 16.29%
Correlation Coefficient = 0.9859
Output
Quantitative measurement of bond-angle-driven electronic structure modification.
↓
Step 5: Orbital Derivation
Using STO-3G basis functions:
Carbon contributes 5 spatial orbitals.
Each oxygen contributes 5 spatial orbitals.
Total Spatial Orbitals
15
Spin Orbitals
30
The complete electronic representation therefore requires 30 spin orbitals and 30 qubits.
↓
Step 6: Active Space Selection
To reduce quantum resources two active spaces are created.
Model A
CAS(4e,4o)
4 Active Electrons
4 Spatial Orbitals
8 Spin Orbitals
8 Qubits
Model B
CAS(6e,6o)
6 Active Electrons
6 Spatial Orbitals
12 Spin Orbitals
12 Qubits
Output
Reduced quantum representations suitable for simulation.
↓
Step 7: Fermionic Hamiltonian Construction
Construct second quantized electronic Hamiltonians from the selected active spaces.
Output
CAS(4e,4o)
456 Fermionic Terms
↓
Step 8: Jordan-Wigner Transformation
Transform fermionic operators into qubit operators.
Results
CAS(4e,4o)
8 Qubits
161 Pauli Terms
CAS(6e,6o)
12 Qubits
471 Pauli Terms
Output
Qubit Hamiltonians suitable for quantum algorithms.
↓
Step 9: Exact Ground State Energy Calculation
Perform exact diagonalisation of the qubit Hamiltonians.
Results
CAS(4e,4o)
Exact Ground State Energy
−4.722761228 Ha
CAS(6e,6o)
Exact Ground State Energy
−10.301365644 Ha
Output
Reference quantum energies.
↓
Step 10: Variational Quantum Eigensolver Validation
Apply:
TwoLocal Ansatz
SLSQP Optimizer
Statevector Estimator
Results
Exact Energy
−4.722761228 Ha
Best VQE Energy
−4.678612914 Ha
Absolute Error
0.044148 Ha
Output
Validation of the reduced quantum model.
↓
Step 11: Active Space Validation
Compare:
Full Model
CAS(4e,4o)
CAS(6e,6o)
Complexity Results
CAS(4e,4o)
8 Qubits
161 Pauli Terms
256-State Hilbert Space
CAS(6e,6o)
12 Qubits
471 Pauli Terms
4096-State Hilbert Space
Output
Assessment of accuracy versus computational complexity.
↓
Step 12: Carbon Activation Analysis
Investigate how bond-angle deformation modifies electronic properties associated with CO₂ activation.
Observations
Bond-angle reduction causes a continuous decrease in HOMO-LUMO gap.
A 16.29% reduction in HOMO-LUMO gap is observed between 180° and 140° configurations.
A strong correlation of 0.9859 exists between bond-angle variation and HOMO-LUMO gap evolution.
Output
Evidence of significant bond-angle-driven electronic structure modification and potential enhancement of CO₂ activation characteristics.
↓
Step 13: Final Results and Discussion
Integrate:
Hartree-Fock Energy Trends
HOMO-LUMO Gap Trends
Correlation Analysis
Active Space Validation
Quantum Hamiltonian Analysis
VQE Validation
Final Scientific Conclusion
Bond-angle deformation significantly alters the electronic structure of CO₂. The observed reduction in HOMO-LUMO gap and the successful reduced-qubit quantum simulations demonstrate the feasibility of using quantum-computing-based electronic structure techniques to investigate bond-angle-driven carbon activation phenomena.
