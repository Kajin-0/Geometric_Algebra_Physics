"""Exact checks for chapter 3: differential operators and the magnetic square.

Run: python quantum/check_q4.py
Dependency: SymPy. No numerical sampling or finite-difference approximation.

The generic-function identities are formal identities on smooth test spinors.
They do not prove self-adjointness, an error bound for the nonrelativistic
limit, completeness of Landau eigenstates, or a choice of quantum dynamics.
The Gaussian check is transverse (two dimensional), not an L2(R3) zero mode.
"""

from collections import Counter
from time import perf_counter

import sympy as sp


started = perf_counter()
counts = Counter()


def check(group, label, actual, expected):
    """Count one mathematical identity, regardless of its matrix dimension."""
    difference = actual - expected
    entries = list(difference) if isinstance(difference, sp.MatrixBase) else [difference]
    residuals = [sp.simplify(sp.expand(entry)) for entry in entries]
    if any(residual != 0 for residual in residuals):
        raise AssertionError(f"{group}: {label}: {residuals}")
    counts[group] += 1


i = sp.I
hbar, mass, light = sp.symbols("hbar m c", positive=True, real=True)
charge = sp.symbols("q", real=True)
x, y, z, time = sp.symbols("x y z t", real=True)
coords = (x, y, z)
arguments = (*coords, time)
potential = [sp.Function(name)(*arguments) for name in ("A_x", "A_y", "A_z")]
scalar_potential = sp.Function("Phi")(*arguments)
f = sp.Function("f")(*arguments)
g = sp.Function("g")(*arguments)
psi = sp.Matrix([f, g])
identity = sp.eye(2)
sigma = (
    sp.Matrix([[0, 1], [1, 0]]),
    sp.Matrix([[0, -i], [i, 0]]),
    sp.diag(1, -1),
)


def momentum(axis, expression, potentials=potential):
    return -i * hbar * expression.diff(coords[axis]) - charge * potentials[axis] * expression


def pauli_momentum(expression):
    return sum((sigma[axis] * momentum(axis, expression) for axis in range(3)), sp.zeros(2, 1))


field = sp.Matrix([
    potential[2].diff(y) - potential[1].diff(z),
    potential[0].diff(z) - potential[2].diff(x),
    potential[1].diff(x) - potential[0].diff(y),
])
spin_field = sum((sigma[axis] * field[axis] for axis in range(3)), sp.zeros(2))

# Actual differential operators act on arbitrary functions, including on A_j f.
for first, second, remaining in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
    commutator = momentum(first, momentum(second, f)) - momentum(second, momentum(first, f))
    check("general differential identities", f"momentum commutator {first}{second}",
          commutator, i * charge * hbar * field[remaining] * f)

pi_squared = sum((momentum(axis, momentum(axis, psi)) for axis in range(3)), sp.zeros(2, 1))
check("general differential identities", "full Pauli square on an arbitrary spinor",
      pauli_momentum(pauli_momentum(psi)), pi_squared - charge * hbar * spin_field * psi)

expanded_scalar_square = (
    -hbar**2 * sum((psi.diff(axis, 2) for axis in coords), sp.zeros(2, 1))
    + i * charge * hbar * sum((potential[axis].diff(coords[axis]) * psi
                               + 2 * potential[axis] * psi.diff(coords[axis])
                               for axis in range(3)), sp.zeros(2, 1))
    + charge**2 * sum(component**2 for component in potential) * psi
)
check("general differential identities", "divergence term in scalar kinetic square",
      pi_squared, expanded_scalar_square)

# The full time-dependent U(1) transformation fixes both signs.
chi = sp.Function("chi", real=True)(*arguments)
phase = sp.exp(i * charge * chi / hbar)
new_potential = [potential[axis] + chi.diff(coords[axis]) for axis in range(3)]
new_scalar_potential = scalar_potential - chi.diff(time)
for axis in range(3):
    check("gauge covariance", f"spatial covariant momentum {axis}",
          momentum(axis, phase * f, new_potential), phase * momentum(axis, f))
check("gauge covariance", "temporal covariant energy",
      i * hbar * (phase * f).diff(time) - charge * new_scalar_potential * phase * f,
      phase * (i * hbar * f.diff(time) - charge * scalar_potential * f))

# Relativistic algebra: the momenta here commute (the free problem).
px, py, pz = sp.symbols("p_x p_y p_z", real=True)
zero = sp.zeros(2)
alpha = [sp.BlockMatrix([[zero, component], [component, zero]]).as_explicit() for component in sigma]
beta = sp.diag(1, 1, -1, -1)
dirac_free = light * sum((alpha[j] * p for j, p in enumerate((px, py, pz))), sp.zeros(4)) + beta * mass * light**2
check("free relativistic factorization", "four-component Dirac square",
      dirac_free**2, (light**2 * (px**2 + py**2 + pz**2) + mass**2 * light**4) * sp.eye(4))

b0, b1, b2, b3 = sp.symbols("b_0 b_1 b_2 b_3", real=True)
candidate_beta = b0 * identity + b1 * sigma[0] + b2 * sigma[1] + b3 * sigma[2]
anticommutators = [candidate_beta * component + component * candidate_beta for component in sigma]
equations = [part for matrix in anticommutators for entry in matrix
             for part in sp.expand_complex(sp.expand(entry)).as_real_imag() if part != 0]
solution = sp.linsolve(equations, (b0, b1, b2, b3))
if solution != sp.FiniteSet((0, 0, 0, 0)):
    raise AssertionError(f"Unexpected 2x2 mass-matrix solution: {solution}")
counts["free relativistic factorization"] += 1

# Uniform B in the z direction. b denotes |q B|, and sign denotes sign(q B).
# Checking the two signs separately avoids an unproved symbolic sign**2 = 1.
b = sp.symbols("abs_qB", positive=True, real=True)
transverse_f = sp.Function("F")(x, y)
number, spin_eigenvalue = sp.symbols("n eta", real=True)
for sign in (1, -1):
    def landau_px(expression):
        return -i * hbar * expression.diff(x)

    def landau_py(expression):
        return -i * hbar * expression.diff(y) - sign * b * x * expression

    def lowering(expression):
        return (landau_px(expression) + i * sign * landau_py(expression)) / sp.sqrt(2 * hbar * b)

    def raising(expression):
        return (landau_px(expression) - i * sign * landau_py(expression)) / sp.sqrt(2 * hbar * b)

    check("uniform-field spectra", f"ladder commutator sign={sign}",
          lowering(raising(transverse_f)) - raising(lowering(transverse_f)), transverse_f)
    transverse_square = landau_px(landau_px(transverse_f)) + landau_py(landau_py(transverse_f))
    check("uniform-field spectra", f"orbital number-operator identity sign={sign}",
          transverse_square, 2 * hbar * b * (raising(lowering(transverse_f)) + transverse_f / 2))
    energy = hbar * b / mass * (number + sp.Rational(1, 2) - sign * spin_eigenvalue / 2)
    check("uniform-field spectra", f"favored n=0 spin cancellation sign={sign}",
          energy.subs({number: 0, spin_eigenvalue: sign}), 0)

    # A normalizable transverse Gaussian in symmetric gauge q A=(-s b y/2,s b x/2,0).
    gaussian = sp.exp(-b * (x**2 + y**2) / (4 * hbar))
    polarized = sp.Matrix([gaussian, 0]) if sign == 1 else sp.Matrix([0, gaussian])

    def symmetric_px(expression):
        return -i * hbar * expression.diff(x) + sign * b * y * expression / 2

    def symmetric_py(expression):
        return -i * hbar * expression.diff(y) - sign * b * x * expression / 2

    zero_mode_residual = sigma[0] * symmetric_px(polarized) + sigma[1] * symmetric_py(polarized)
    check("transverse zero modes", f"explicit polarized Gaussian sign={sign}",
          zero_mode_residual, sp.zeros(2, 1))

# With B>0 and electron charge -e, parallel spin has the higher Zeeman energy.
positive_charge, positive_field = sp.symbols("e B", positive=True, real=True)
electron_spin_hamiltonian = positive_charge * hbar * positive_field * sigma[2] / (2 * mass)
check("charge and spin interpretation", "electron spin-parallel minus antiparallel energy",
      electron_spin_hamiltonian[0, 0] - electron_spin_hamiltonian[1, 1],
      positive_charge * hbar * positive_field / mass)

# Exact time-dependent electromagnetic square, with operator order retained.
def covariant_energy(expression):
    return i * hbar * expression.diff(time) - charge * scalar_potential * expression


electric_field = sp.Matrix([
    -scalar_potential.diff(axis) - potential[j].diff(time)
    for j, axis in enumerate(coords)
])
for axis in range(3):
    check("spacetime electromagnetic square", f"energy-momentum commutator {axis}",
          covariant_energy(momentum(axis, f)) - momentum(axis, covariant_energy(f)),
          i * charge * hbar * electric_field[axis] * f)


def dirac_kinetic_mass(expression):
    return light * sum((alpha[j] * momentum(j, expression) for j in range(3)), sp.zeros(4, 1)) + beta * mass * light**2 * expression


dirac_psi = sp.Matrix([f, g, sp.Function("u")(*arguments), sp.Function("v")(*arguments)])
first_order_residual = covariant_energy(dirac_psi) - dirac_kinetic_mass(dirac_psi)
ordered_square = covariant_energy(first_order_residual) + dirac_kinetic_mass(first_order_residual)
dirac_pi_squared = sum((momentum(j, momentum(j, dirac_psi)) for j in range(3)), sp.zeros(4, 1))
Sigma = [sp.diag(component, component) for component in sigma]
magnetic_dirac = sum((Sigma[j] * field[j] for j in range(3)), sp.zeros(4))
electric_dirac = sum((alpha[j] * electric_field[j] for j in range(3)), sp.zeros(4))
expanded_covariant_square = (
    covariant_energy(covariant_energy(dirac_psi))
    - light**2 * dirac_pi_squared
    - mass**2 * light**4 * dirac_psi
    + charge * hbar * light**2 * magnetic_dirac * dirac_psi
    - i * charge * hbar * light * electric_dirac * dirac_psi
)
check("spacetime electromagnetic square", "full ordered square on an arbitrary four-component field",
      ordered_square, expanded_covariant_square)

# A free rest solution of the second-order equation need not solve the first.
wrong_frequency = sp.Matrix([0, 0, sp.exp(-i * mass * light**2 * time / hbar), 0])
check("squaring loses a constraint", "wrong-frequency rest spinor solves squared equation",
      -hbar**2 * wrong_frequency.diff(time, 2) - mass**2 * light**4 * wrong_frequency,
      sp.zeros(4, 1))
check("squaring loses a constraint", "nonzero first-order rest residual",
      i * hbar * wrong_frequency.diff(time) - beta * mass * light**2 * wrong_frequency,
      2 * mass * light**2 * wrong_frequency)

elapsed = perf_counter() - started
print(f"PASS: {sum(counts.values())} exact identities/linear-system checks; SymPy {sp.__version__}")
for group, count in counts.items():
    print(f"  {group}: {count}")
print(f"Runtime: {elapsed:.3f} s")
print("Scope: arbitrary smooth test functions for the operator identities; both signs of qB for the uniform-field checks.")
print("Not checked: self-adjoint domains, nonrelativistic approximation error, experimental g factors, or teaching efficacy.")
