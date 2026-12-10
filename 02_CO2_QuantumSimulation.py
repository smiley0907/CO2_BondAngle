import numpy as np

from qiskit_nature.second_q.formats.molecule_info import MoleculeInfo
from qiskit_nature.second_q.drivers import PySCFDriver
from qiskit_nature.second_q.transformers import ActiveSpaceTransformer
from qiskit_nature.second_q.mappers import JordanWignerMapper

from qiskit.primitives import StatevectorEstimator

from qiskit.circuit.library import TwoLocal

from qiskit_algorithms.minimum_eigensolvers import VQE
from qiskit_algorithms.optimizers import SLSQP


print("=" * 60)
print("CO2 QUANTUM SIMULATION")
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


print("\nFULL MODEL")
print("------------------")

print(
    "Spatial Orbitals :",
    problem.num_spatial_orbitals
)

print(
    "Particles :",
    problem.num_particles
)


spatial_orbitals = problem.num_spatial_orbitals

spin_orbitals = spatial_orbitals * 2

print(
    "Spin Orbitals :",
    spin_orbitals
)

print(
    "Qubits Required :",
    spin_orbitals
)


transformer = ActiveSpaceTransformer(
    num_electrons=4,
    num_spatial_orbitals=4
)

reduced_problem = transformer.transform(
    problem
)


print("\nACTIVE SPACE MODEL")
print("------------------")

print(
    "Spatial Orbitals :",
    reduced_problem.num_spatial_orbitals
)

print(
    "Particles :",
    reduced_problem.num_particles
)

active_spatial = reduced_problem.num_spatial_orbitals

active_spin = active_spatial * 2

print(
    "Active Spin Orbitals :",
    active_spin
)

print(
    "Target Qubits :",
    active_spin
)


second_q_op = (
    reduced_problem
    .hamiltonian
    .second_q_op()
)

print("\nFERMIONIC HAMILTONIAN")
print("------------------")

print(
    "Fermionic Terms :",
    len(second_q_op)
)


mapper = JordanWignerMapper()

qubit_hamiltonian = mapper.map(
    second_q_op
)


print("\nQUBIT HAMILTONIAN")
print("------------------")

print(
    "Qubits :",
    qubit_hamiltonian.num_qubits
)

print(
    "Pauli Terms :",
    len(qubit_hamiltonian)
)


ham_matrix = qubit_hamiltonian.to_matrix()

eigvals = np.linalg.eigvalsh(
    ham_matrix
)

exact_energy = eigvals[0]

print("\nEXACT GROUND STATE ENERGY")
print("------------------")

print(exact_energy)


ansatz = TwoLocal(
    num_qubits=qubit_hamiltonian.num_qubits,
    rotation_blocks="ry",
    entanglement_blocks="cz",
    reps=4
)


optimizer = SLSQP(
    maxiter=500
)

estimator = StatevectorEstimator()


vqe = VQE(
    estimator=estimator,
    ansatz=ansatz,
    optimizer=optimizer
)


result = vqe.compute_minimum_eigenvalue(
    qubit_hamiltonian
)

vqe_energy = result.eigenvalue.real

error = abs(
    exact_energy - vqe_energy
)


print("\nVQE VALIDATION")
print("------------------")

print(
    "Exact Energy :",
    exact_energy
)

print(
    "VQE Energy :",
    vqe_energy
)

print(
    "Absolute Error :",
    error
)


print("\nSUMMARY")
print("------------------")

print("Spatial Orbitals :", spatial_orbitals)

print("Spin Orbitals :", spin_orbitals)

print("Active Spatial Orbitals :",
      active_spatial)

print("Active Spin Orbitals :",
      active_spin)

print("Qubits :",
      qubit_hamiltonian.num_qubits)

print("Pauli Terms :",
      len(qubit_hamiltonian))

print("Exact Energy :",
      exact_energy)

print("VQE Energy :",
      vqe_energy)

print("Error :",
      error)
