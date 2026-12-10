# Quantum Computing for CO₂ Bond Angle Driven Electronic Structure and Carbon Activation

## Research Workflow

### Step 1: CO₂ Geometry Construction

Generate CO₂ molecular structures for multiple O-C-O bond angles while maintaining a fixed C-O bond length of 1.16 Å.

**Bond Angles Investigated**

- 180°
- 170°
- 160°
- 150°
- 140°

**Output**

- Angle-dependent CO₂ geometries

---

### Step 2: Hartree-Fock Electronic Structure Calculation

Perform Restricted Hartree-Fock calculations using the STO-3G basis set.

**Output**

- Hartree-Fock Energy
- Molecular Orbital Energies
- Occupied Molecular Orbitals
- Virtual Molecular Orbitals

---

### Step 3: HOMO-LUMO Analysis

Extract:

- HOMO Energy
- LUMO Energy
- HOMO-LUMO Gap

**Output**

- Electronic structure descriptors

---

### Step 4: Correlation and Gap Reduction Analysis

**Results**

| Metric | Value |
|----------|-----------|
| Gap at 180° | 0.723757 Ha |
| Gap at 140° | 0.605863 Ha |
| Gap Reduction | 16.29% |
| Correlation Coefficient | 0.9859 |

**Output**

- Quantitative measurement of bond-angle-driven electronic structure modification

---

### Step 5: Orbital Derivation

Using STO-3G basis functions:

- Carbon → 5 spatial orbitals
- Oxygen 1 → 5 spatial orbitals
- Oxygen 2 → 5 spatial orbitals

**Results**

| Quantity | Value |
|----------|---------|
| Spatial Orbitals | 15 |
| Spin Orbitals | 30 |
| Qubits Required | 30 |

---

### Step 6: Active Space Selection

#### CAS(4e,4o)

| Quantity | Value |
|----------|---------|
| Active Electrons | 4 |
| Spatial Orbitals | 4 |
| Spin Orbitals | 8 |
| Qubits | 8 |

#### CAS(6e,6o)

| Quantity | Value |
|----------|---------|
| Active Electrons | 6 |
| Spatial Orbitals | 6 |
| Spin Orbitals | 12 |
| Qubits | 12 |

---

### Step 7: Fermionic Hamiltonian Construction

**Result**

| Model | Fermionic Terms |
|---------|---------|
| CAS(4e,4o) | 456 |

---

### Step 8: Jordan-Wigner Mapping

| Model | Qubits | Pauli Terms |
|---------|---------|---------|
| CAS(4e,4o) | 8 | 161 |
| CAS(6e,6o) | 12 | 471 |

---

### Step 9: Exact Ground-State Energy Calculation

| Model | Exact Energy (Ha) |
|---------|---------|
| CAS(4e,4o) | -4.722761228 |
| CAS(6e,6o) | -10.301365644 |

---

### Step 10: VQE Validation

| Metric | Value |
|---------|---------|
| Exact Energy | -4.722761228 |
| Best VQE Energy | -4.678612914 |
| Error | 0.044148 Ha |

---

### Step 11: Active Space Validation

| Model | Qubits | Pauli Terms | Hilbert Space |
|---------|---------|---------|---------|
| CAS(4e,4o) | 8 | 161 | 256 |
| CAS(6e,6o) | 12 | 471 | 4096 |

---

### Step 12: Carbon Activation Analysis

#### Key Findings

- HOMO-LUMO gap reduced by **16.29%**
- Correlation coefficient = **0.9859**
- Bond-angle reduction significantly modifies the electronic structure of CO₂
- Quantum simulations successfully reproduced electronic structure changes using reduced-qubit representations

---

## Repository Structure

```text
01_CO2_ElectronicStructure_Analysis.py
02_CO2_QuantumSimulation.py
03_CO2_ActiveSpace_Validation.py
04_CO2_Final_Results_and_CarbonActivation.py
```
