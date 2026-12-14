"""Exact checks for chapter 5: unitary evolution, rotors, and conserved data.

Run: python quantum/check_q6.py
Dependency: SymPy. No random sampling or floating-point tolerances.

General qubit identities use arbitrary real Hamiltonian and Bloch coefficients.
The written argument supplies |r| <= 1 and 0 <= eta <= 1 where states are
interpreted physically. The pure-state Fubini--Study convention is
ds^2 = <dpsi|dpsi> - |<psi|dpsi>|^2, one quarter of the unit Bloch-sphere
metric. Mixed-state Bloch speed is not identified with that pure-state metric.

The checks establish exact algebra, explicit propagators, tangent metrics, and
an attaining orthogonalization example. They do not prove the general
path-length inequality, physical validity of a chosen Hamiltonian, arbitrary
time-ordered solutions, infinite-dimensional operator domains, or teaching
effectiveness.
"""

from collections import Counter
from time import perf_counter

import sympy as sp


started = perf_counter()
counts = Counter()


def exact_zero(expression):
    """Normalize exact polynomial, trigonometric, and phase expressions."""
    # Exact exponential rewriting handles half-angle powers and the sphere
    # section uniformly, without slow or incomplete trigonometric heuristics.
    return sp.simplify(sp.expand(expression.rewrite(sp.exp)))


def check(group, label, actual, expected):
    """Count one mathematical statement, not individual matrix entries."""
    difference = actual - expected
    entries = list(difference) if isinstance(difference, sp.MatrixBase) else [difference]
    residuals = [exact_zero(entry) for entry in entries]
    if any(residual != 0 for residual in residuals):
        raise AssertionError(f"{group}: {label}: {residuals}")
    counts[group] += 1


i = sp.I
identity = sp.eye(2)
X = sp.Matrix([[0, 1], [1, 0]])
Y = sp.Matrix([[0, -i], [i, 0]])
Z = sp.diag(1, -1)
sigma = (X, Y, Z)
hbar = sp.symbols("hbar", positive=True, real=True)
h0 = sp.symbols("h_0", real=True)
omega = sp.symbols("omega", positive=True, real=True)
eta, theta, time = sp.symbols("eta theta t", real=True)


def pauli(vector):
    return sum((vector[j] * sigma[j] for j in range(3)), sp.zeros(2))


def expectation(state, operator):
    return sp.expand(sp.trace(state * operator))


def variance(state, operator):
    return sp.expand(expectation(state, operator**2) - expectation(state, operator)**2)


def inner(first, second):
    return (first.conjugate().T * second)[0]


Omega = sp.Matrix(sp.symbols("Omega_x Omega_y Omega_z", real=True))
r = sp.Matrix(sp.symbols("r_x r_y r_z", real=True))
a = sp.Matrix(sp.symbols("a_x a_y a_z", real=True))
rho = (identity + pauli(r)) / 2
H = h0 * identity + hbar * pauli(Omega) / 2
A = pauli(a)
rho_dot = -i * (H * rho - rho * H) / hbar
r_dot = Omega.cross(r)
energy_variance = variance(rho, H)

check("general evolution identities", "von Neumann equation gives the signed Bloch rotation",
      rho_dot, pauli(r_dot) / 2)
check("general evolution identities", "trace, Bloch norm, and purity tangent conservation",
      sp.Matrix([sp.trace(rho_dot), 2 * r.dot(r_dot),
                 sp.trace(rho_dot * rho + rho * rho_dot)]), sp.zeros(3, 1))
check("general evolution identities", "Ehrenfest sign for an arbitrary fixed observable",
      sp.Matrix([sp.trace(rho_dot * A),
                 i * expectation(rho, H * A - A * H) / hbar]),
      sp.Matrix([a.dot(r_dot), a.dot(r_dot)]))
check("general evolution identities", "energy spread is independent of scalar energy offset",
      energy_variance, hbar**2 * (Omega.dot(Omega) - Omega.dot(r)**2) / 4)
check("general evolution identities", "Bloch speed and mixedness decomposition",
      4 * energy_variance / hbar**2,
      r_dot.dot(r_dot) + Omega.dot(Omega) * (1 - r.dot(r)))
check("general evolution identities", "first two energy moments for a fixed Hamiltonian",
      sp.Matrix([sp.trace(rho_dot * H), sp.trace(rho_dot * H**2)]), sp.zeros(2, 1))

# The active state rotation and the Heisenberg observable rotation have
# opposite coefficient-vector signs. The scalar energy phase is factored out.
U_z = sp.cos(theta / 2) * identity - i * sp.sin(theta / 2) * Z
H_z = h0 * identity + hbar * omega * Z / 2
check("rotor and picture conventions", "unitarity of the z rotor",
      U_z.conjugate().T * U_z, identity)
check("rotor and picture conventions", "active rotation of x",
      U_z * X * U_z.conjugate().T, sp.cos(theta) * X + sp.sin(theta) * Y)
check("rotor and picture conventions", "Heisenberg rotation of x",
      U_z.conjugate().T * X * U_z, sp.cos(theta) * X - sp.sin(theta) * Y)
check("rotor and picture conventions", "Hermitian time generator for theta=omega*t",
      i * hbar * omega * U_z.diff(theta) * U_z.conjugate().T,
      hbar * omega * Z / 2)

# One central family: equal energy populations, variable transverse purity.
rho_initial = (identity + eta * X) / 2
rho_anchor = U_z * rho_initial * U_z.conjugate().T
r_anchor = sp.Matrix([eta * sp.cos(theta), eta * sp.sin(theta), 0])
projector_plus_x = (identity + X) / 2
check("precession anchor", "evolved density operator",
      rho_anchor, (identity + pauli(r_anchor)) / 2)
check("precession anchor", "x-outcome probability and squared trace distance",
      sp.Matrix([expectation(rho_anchor, projector_plus_x),
                 (r_anchor - sp.Matrix([eta, 0, 0])).dot(
                     r_anchor - sp.Matrix([eta, 0, 0])) / 4]),
      sp.Matrix([(1 + eta * sp.cos(theta)) / 2, eta**2 * sp.sin(theta / 2)**2]))

eigenvalue = sp.symbols("lambda_eig", real=True)
check("precession anchor", "spectrum and purity",
      sp.Matrix([(eigenvalue * identity - rho_anchor).det(),
                 sp.trace(rho_anchor**2)]),
      sp.Matrix([(eigenvalue - (1 + eta) / 2) * (eigenvalue - (1 - eta) / 2),
                 (1 + eta**2) / 2]))
check("precession anchor", "energy mean and variance for every allowed radius",
      sp.Matrix([expectation(rho_anchor, H_z), variance(rho_anchor, H_z)]),
      sp.Matrix([h0, hbar**2 * omega**2 / 4]))
check("precession anchor", "physical-time Bloch speed",
      omega**2 * r_anchor.diff(theta).dot(r_anchor.diff(theta)), eta**2 * omega**2)

centered_x = X - expectation(rho_anchor, X) * identity
centered_y = Y - expectation(rho_anchor, Y) * identity
variance_x = expectation(rho_anchor, centered_x**2)
variance_y = expectation(rho_anchor, centered_y**2)
covariance_xy = expectation(rho_anchor, (centered_x * centered_y + centered_y * centered_x) / 2)
commutator_xy = expectation(rho_anchor, X * Y - Y * X) / (2 * i)
check("precession anchor", "individual uncertainty moments",
      sp.Matrix([variance_x, variance_y, covariance_xy, commutator_xy]),
      sp.Matrix([1 - eta**2 * sp.cos(theta)**2,
                 1 - eta**2 * sp.sin(theta)**2,
                 -eta**2 * sp.cos(theta) * sp.sin(theta), 0]))
check("precession anchor", "full uncertainty gap is conserved",
      variance_x * variance_y - covariance_xy**2 - commutator_xy**2, 1 - eta**2)

# Stationary density operators can have nonzero energy spread.
rho_stationary = (identity + eta * Z) / 2
check("stationary state contrast", "diagonal mixed state is stationary with energy spread",
      sp.Matrix(list(-i * (H_z * rho_stationary - rho_stationary * H_z) / hbar)
                + [variance(rho_stationary, H_z)]),
      sp.Matrix([0, 0, 0, 0, hbar**2 * omega**2 * (1 - eta**2) / 4]))
ket_plus_z = sp.Matrix([1, 0])
check("stationary state contrast", "pure eigenstate changes only its phase",
      U_z * ket_plus_z, sp.exp(-i * theta / 2) * ket_plus_z)

# The pure equatorial orbit includes an arbitrary scalar-energy phase.
# Its projected tangent removes that phase automatically.
ket_initial = sp.Matrix([1, 1]) / sp.sqrt(2)
ket_time = sp.exp(-i * h0 * time / hbar) * sp.Matrix([
    sp.exp(-i * omega * time / 2),
    sp.exp(i * omega * time / 2),
]) / sp.sqrt(2)
ket_dot = ket_time.diff(time)
phase_tangent = inner(ket_time, ket_dot)
tangent_norm = inner(ket_dot, ket_dot)
projected_speed_squared = tangent_norm - sp.conjugate(phase_tangent) * phase_tangent
check("pure projective speed", "normalization and Schrödinger equation",
      sp.Matrix(list(i * hbar * ket_dot - H_z * ket_time)
                + [inner(ket_time, ket_time)]),
      sp.Matrix([0, 0, 1]))
check("pure projective speed", "Fubini-Study speed discards the scalar-energy phase",
      sp.Matrix([phase_tangent, tangent_norm, projected_speed_squared]),
      sp.Matrix([-i * h0 / hbar, h0**2 / hbar**2 + omega**2 / 4, omega**2 / 4]))
overlap = inner(ket_initial, ket_time)
check("pure projective speed", "endpoint transition probability",
      sp.conjugate(overlap) * overlap, sp.cos(omega * time / 2)**2)
orthogonalization_time = sp.pi / omega
check("pure projective speed", "orthogonalization and Mandelstam-Tamm attainment",
      sp.Matrix([overlap.subs(time, orthogonalization_time),
                 orthogonalization_time * (hbar * omega / 2) / hbar]),
      sp.Matrix([0, sp.pi / 2]))

# A full pure-state sphere section, not only the equatorial orbit. The
# dynamical derivative is computed from the arbitrary Hamiltonian above.
polar, azimuth = sp.symbols("polar azimuth", real=True)
ket_section = sp.Matrix([sp.cos(polar / 2), sp.exp(i * azimuth) * sp.sin(polar / 2)])
n = sp.Matrix([sp.sin(polar) * sp.cos(azimuth),
               sp.sin(polar) * sp.sin(azimuth), sp.cos(polar)])
section_dot = -i * H * ket_section / hbar
section_phase_tangent = inner(ket_section, section_dot)
section_projected_speed = inner(section_dot, section_dot) - (
    sp.conjugate(section_phase_tangent) * section_phase_tangent
)
check("pure projective speed", "pure sphere section and Bloch projector",
      ket_section * ket_section.conjugate().T, (identity + pauli(n)) / 2)
check("pure projective speed", "general pure-state metric equals one quarter Bloch speed squared",
      section_projected_speed, Omega.cross(n).dot(Omega.cross(n)) / 4)

# Time ordering: the rightmost pulse acts first. Two exact pi/2 pulses
# already distinguish order at the level of observable probabilities.
U_x_quarter = (identity - i * X) / sp.sqrt(2)
U_z_quarter = (identity - i * Z) / sp.sqrt(2)
rho_plus_z = (identity + Z) / 2
U_x_then_z = U_z_quarter * U_x_quarter
U_z_then_x = U_x_quarter * U_z_quarter
rho_x_then_z = U_x_then_z * rho_plus_z * U_x_then_z.conjugate().T
rho_z_then_x = U_z_then_x * rho_plus_z * U_z_then_x.conjugate().T
check("pulse order", "exact noncommuting propagator difference",
      U_x_then_z - U_z_then_x, -i * Y)
check("pulse order", "x then z sends plus-z to plus-x",
      rho_x_then_z, (identity + X) / 2)
check("pulse order", "z then x sends plus-z to minus-y",
      rho_z_then_x, (identity - Y) / 2)
check("pulse order", "the order difference is experimentally distinguishable",
      sp.Matrix([expectation(rho_x_then_z, projector_plus_x),
                 expectation(rho_z_then_x, projector_plus_x)]),
      sp.Matrix([1, sp.Rational(1, 2)]))
Omega_second = sp.Matrix(sp.symbols("Lambda_x Lambda_y Lambda_z", real=True))
H_second = hbar * pauli(Omega_second) / 2
check("pulse order", "commutator of Hamiltonians at different times",
      H * H_second - H_second * H,
      i * hbar**2 * pauli(Omega.cross(Omega_second)) / 2)

elapsed = perf_counter() - started
print(f"PASS: {sum(counts.values())} exact identities/propagator checks; SymPy {sp.__version__}")
for group, count in counts.items():
    print(f"  {group}: {count}")
print(f"Runtime: {elapsed:.3f} s")
print("Scope: general qubit generator identities, exact finite rotations, uncertainty transport, pure-state tangent geometry, stationary mixed states, and ordered pulses.")
print("Not checked: the general path-length inequality, physical Hamiltonian selection, arbitrary time-ordered solutions, infinite-dimensional domains, experimental values, or teaching efficacy.")
