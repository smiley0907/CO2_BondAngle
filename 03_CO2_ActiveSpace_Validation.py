import numpy as np
import pandas as pd

from qiskit_nature.second_q.formats.molecule_info import MoleculeInfo
from qiskit_nature.second_q.drivers import PySCFDriver
from qiskit_nature.second_q.transformers import ActiveSpaceTransformer
from qiskit_nature.second_q.mappers import JordanWignerMapper


print("=" * 60)
print("ACTIVE SPACE VALIDATION")
print("=" * 60)


molecule = MoleculeInfo(
    symbols=["C", "O", "O"],
    coords=[
        (0.0, 0.0, 0.0),
        (1.16, 0.0, 0.0),
        (-1.16, 0.0, 0.0)
    ],
    multiplicity=1,
    charge=0
)

driver = PySCFDriver.from_molecule(
    molecule,
    basis="sto3g"
)

problem = driver.run()


# -------------------------
# CAS(4e,4o)
# -------------------------

cas4 = ActiveSpaceTransformer(
    num_electrons=4,
    num_spatial_orbitals=4
)

reduced_problem_4 = cas4.transform(
    problem
)

second_q_op_4 = (
    reduced_problem_4
    .hamiltonian
    .second_q_op()
)

mapper = JordanWignerMapper()

qubit_hamiltonian_4 = mapper.map(
    second_q_op_4
)

matrix_4 = qubit_hamiltonian_4.to_matrix()

eigvals_4 = np.linalg.eigvalsh(
    matrix_4
)

energy_4 = eigvals_4[0]


# -------------------------
# CAS(6e,6o)
# -------------------------

cas6 = ActiveSpaceTransformer(
    num_electrons=6,
    num_spatial_orbitals=6
)

reduced_problem_6 = cas6.transform(
    problem
)

second_q_op_6 = (
    reduced_problem_6
    .hamiltonian
    .second_q_op()
)

qubit_hamiltonian_6 = mapper.map(
    second_q_op_6
)

matrix_6 = qubit_hamiltonian_6.to_matrix()

eigvals_6 = np.linalg.eigvalsh(
    matrix_6
)

energy_6 = eigvals_6[0]


results = pd.DataFrame({

    "Model": [
        "CAS(4e,4o)",
        "CAS(6e,6o)"
    ],

    "Active Electrons": [
        4,
        6
    ],

    "Spatial Orbitals": [
        4,
        6
    ],

    "Spin Orbitals": [
        8,
        12
    ],

    "Qubits": [
        qubit_hamiltonian_4.num_qubits,
        qubit_hamiltonian_6.num_qubits
    ],

    "Pauli Terms": [
        len(qubit_hamiltonian_4),
        len(qubit_hamiltonian_6)
    ],

    "Hilbert Space": [
        2**qubit_hamiltonian_4.num_qubits,
        2**qubit_hamiltonian_6.num_qubits
    ],

    "Exact Energy": [
        energy_4,
        energy_6
    ]
})

print("\n")
print(results)


pauli_growth = (
    len(qubit_hamiltonian_6)
    /
    len(qubit_hamiltonian_4)
)

hilbert_growth = (
    (2**qubit_hamiltonian_6.num_qubits)
    /
    (2**qubit_hamiltonian_4.num_qubits)
)

print("\nCOMPLEXITY ANALYSIS")
print("---------------------------")

print(
    "Pauli Term Growth :",
    round(pauli_growth, 2)
)

print(
    "Hilbert Space Growth :",
    round(hilbert_growth, 2)
)

results.to_csv(
    "CO2_ActiveSpace_Validation.csv",
    index=False
)

print("\nResults Saved")
