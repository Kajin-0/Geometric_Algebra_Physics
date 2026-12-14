"""Exact checks for chapter 4: covariance, commutators, and uncertainty.

Run: python quantum/check_q5.py
Dependency: SymPy. No random sampling or floating-point tolerances.

Polynomial qubit identities use arbitrary real Bloch and observable vectors;
the physical domain |r| <= 1 is imposed in the written argument. The sum-bound
checks verify its spectral ingredients and attaining states, not an inequality
by numerical examples. Continuum checks use actual differential operators on
normalizable Schwartz wavefunctions, not finite matrix truncations of [Q,P].
They do not prove general operator-domain or measurement-disturbance theorems.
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
identity = sp.eye(2)
sigma = (
    sp.Matrix([[0, 1], [1, 0]]),
    sp.Matrix([[0, -i], [i, 0]]),
    sp.diag(1, -1),
)


def pauli(vector):
    return sum((vector[j] * sigma[j] for j in range(3)), sp.zeros(2))


def expectation(rho, operator):
    return sp.expand(sp.trace(rho * operator))


def pair_moments(rho, first, second):
    mean_first = expectation(rho, first)
    mean_second = expectation(rho, second)
    centered_first = first - mean_first * identity
    centered_second = second - mean_second * identity
    variance_first = expectation(rho, centered_first**2)
    variance_second = expectation(rho, centered_second**2)
    ordered = expectation(rho, centered_first * centered_second)
    reversed_order = expectation(rho, centered_second * centered_first)
    covariance = sp.expand((ordered + reversed_order) / 2)
    commutator = sp.expand((ordered - reversed_order) / (2 * i))
    return mean_first, mean_second, variance_first, variance_second, covariance, commutator, ordered


a = sp.Matrix(sp.symbols("a_x a_y a_z", real=True))
b = sp.Matrix(sp.symbols("b_x b_y b_z", real=True))
r = sp.Matrix(sp.symbols("r_x r_y r_z", real=True))
rho = (identity + pauli(r)) / 2
first, second = pauli(a), pauli(b)
mean_a, mean_b, variance_a, variance_b, covariance, commutator, ordered = pair_moments(rho, first, second)
predicted_covariance = a.dot(b) - a.dot(r) * b.dot(r)
predicted_commutator = r.dot(a.cross(b))
area_squared = a.cross(b).dot(a.cross(b))
gram_determinant = sp.expand(variance_a * variance_b - covariance**2 - commutator**2)

check("general qubit identities", "two expectation values",
      sp.Matrix([mean_a, mean_b]), sp.Matrix([a.dot(r), b.dot(r)]))
check("general qubit identities", "two variances",
      sp.Matrix([variance_a, variance_b]),
      sp.Matrix([a.dot(a) - a.dot(r)**2, b.dot(b) - b.dot(r)**2]))
check("general qubit identities", "ordered centered product",
      ordered, predicted_covariance + i * predicted_commutator)
check("general qubit identities", "covariance and commutator from opposite orders",
      sp.Matrix([covariance, commutator]),
      sp.Matrix([predicted_covariance, predicted_commutator]))
check("general qubit identities", "exact Robertson-Schrodinger slack",
      gram_determinant, area_squared * (1 - r.dot(r)))

# Symmetrized covariance is recoverable from the variance of a sum.
sum_operator = first + second
sum_mean = expectation(rho, sum_operator)
sum_variance = expectation(rho, (sum_operator - sum_mean * identity)**2)
check("general qubit identities", "covariance from variance of a sum",
      (sum_variance - variance_a - variance_b) / 2, predicted_covariance)

hbar = sp.symbols("hbar", positive=True, real=True)
spin_moments = pair_moments(rho, hbar * first / 2, hbar * second / 2)
spin_slack = spin_moments[2] * spin_moments[3] - spin_moments[4]**2 - spin_moments[5]**2
check("spin units", "physical spin determinant scaling",
      spin_slack, hbar**4 * area_squared * (1 - r.dot(r)) / 16)

# Anchor and boundary cases are exact substitutions, not statistical samples.
lam = sp.symbols("lambda", real=True)
anchor_r = sp.Matrix([lam / sp.sqrt(2), lam / sp.sqrt(2), 0])
anchor_rho = (identity + pauli(anchor_r)) / 2
anchor = pair_moments(anchor_rho, sigma[0], sigma[1])
anchor_slack = anchor[2] * anchor[3] - anchor[4]**2 - anchor[5]**2
check("anchor and limits", "equatorial mixedness family",
      sp.Matrix([anchor[2], anchor[3], anchor[4], anchor[5], anchor_slack]),
      sp.Matrix([1 - lam**2 / 2, 1 - lam**2 / 2, -lam**2 / 2, 0, 1 - lam**2]))

z_moments = pair_moments((identity + sigma[2]) / 2, sigma[0], sigma[1])
check("anchor and limits", "pure z state",
      sp.Matrix(z_moments[2:6]), sp.Matrix([1, 1, 0, 1]))
mixed_moments = pair_moments(identity / 2, sigma[0], sigma[1])
check("anchor and limits", "maximally mixed state",
      sp.Matrix(mixed_moments[2:6]), sp.Matrix([1, 1, 0, 0]))
scale = sp.symbols("k", real=True)
parallel = pair_moments(rho, first, scale * first)
check("anchor and limits", "parallel observables for arbitrary mixedness",
      parallel[2] * parallel[3] - parallel[4]**2 - parallel[5]**2, 0)

# Unit vectors can be rotated to a=(0,0,1), b=(sqrt(1-d^2),0,d).
# The physical interval is -1 <= d <= 1. The characteristic polynomial
# gives eigenvalues 0,1+d,1-d, hence largest eigenvalue 1+|d|.
d, eigenvalue = sp.symbols("d lambda_eig", real=True)
unit_a = sp.Matrix([0, 0, 1])
unit_b = sp.Matrix([sp.sqrt(1 - d**2), 0, d])
sum_matrix = unit_a * unit_a.T + unit_b * unit_b.T
check("tight sum bound", "spectrum of the two-axis quadratic form",
      (eigenvalue * sp.eye(3) - sum_matrix).det(),
      eigenvalue * (eigenvalue - 1 - d) * (eigenvalue - 1 + d))

# For 0<t<1, d=sign*t. The chosen pure Bloch vector is the appropriate
# normalized bisector and attains Var(A)+Var(B)=1-t.
t = sp.symbols("t", positive=True, real=True)
for sign in (1, -1):
    tilted_b = sp.Matrix([sp.sqrt(1 - t**2), 0, sign * t])
    bisector = (unit_a + sign * tilted_b) / sp.sqrt(2 * (1 + t))
    attained_sum = 2 - unit_a.dot(bisector)**2 - tilted_b.dot(bisector)**2
    check("tight sum bound", f"bisector attainment for dot-product sign={sign}",
          sp.Matrix([bisector.dot(bisector), attained_sum]),
          sp.Matrix([1, 1 - t]))
for endpoint in (1, -1):
    parallel_b = endpoint * unit_a
    attained_sum = 2 - unit_a.dot(unit_a)**2 - parallel_b.dot(unit_a)**2
    check("tight sum bound", f"collinear endpoint d={endpoint}", attained_sum, 0)
orthogonal_b = sp.Matrix([1, 0, 0])
check("tight sum bound", "orthogonal-pair attainment",
      2 - unit_a.dot(unit_a)**2 - orthogonal_b.dot(unit_a)**2, 1)

# An explicit pure non-Gaussian state need not saturate the RS bound.
# Dimensionless Q=x, P=-i d/dx and psi_1=sqrt(2)*x*pi^(-1/4)e^(-x^2/2).
x = sp.symbols("x", real=True)
psi_one = sp.sqrt(2) * x * sp.exp(-x**2 / 2) / sp.pi**sp.Rational(1, 4)


def momentum_one(expression):
    return -i * expression.diff(x)


def oscillator_inner(expression):
    return sp.integrate(sp.expand(sp.conjugate(psi_one) * expression), (x, -sp.oo, sp.oo))


norm_one = oscillator_inner(psi_one)
mean_q = oscillator_inner(x * psi_one)
mean_p = oscillator_inner(momentum_one(psi_one))
second_q = oscillator_inner(x**2 * psi_one)
second_p = oscillator_inner(momentum_one(momentum_one(psi_one)))
ordered_qp = oscillator_inner(x * momentum_one(psi_one))
ordered_pq = oscillator_inner(momentum_one(x * psi_one))
covariance_qp = sp.simplify((ordered_qp + ordered_pq) / 2 - mean_q * mean_p)
commutator_qp = sp.simplify((ordered_qp - ordered_pq) / (2 * i))
variance_q = second_q - mean_q**2
variance_p = second_p - mean_p**2
check("pure oscillator contrast", "normalization of the first excited state", norm_one, 1)
check("pure oscillator contrast", "exact differential-operator moments",
      sp.Matrix([mean_q, mean_p, variance_q, variance_p, covariance_qp, commutator_qp]),
      sp.Matrix([0, 0, sp.Rational(3, 2), sp.Rational(3, 2), 0, sp.Rational(1, 2)]))
check("pure oscillator contrast", "strict Robertson-Schrodinger slack",
      variance_q * variance_p - covariance_qp**2 - commutator_qp**2, 2)

# Magnetic Gaussian: qB=sign*hbar/ell^2, hence hbar*|qB|=hbar^2/ell^2.
# Gaussian polynomial averages are evaluated from exact one-dimensional
# integrals and factorization of the normalized two-dimensional density.
ell = sp.symbols("ell_B", positive=True, real=True)
y = sp.symbols("y", real=True)
gaussian_density_one = sp.exp(-x**2 / (2 * ell**2)) / (sp.sqrt(2 * sp.pi) * ell)
moment_zero = sp.integrate(gaussian_density_one, (x, -sp.oo, sp.oo))
moment_two = sp.integrate(x**2 * gaussian_density_one, (x, -sp.oo, sp.oo))
check("magnetic Gaussian", "Gaussian normalization and coordinate variance",
      sp.Matrix([moment_zero, moment_two]), sp.Matrix([1, ell**2]))
coordinate_moments = {0: moment_zero, 1: sp.S.Zero, 2: moment_two}
gaussian = sp.exp(-(x**2 + y**2) / (4 * ell**2)) / sp.sqrt(2 * sp.pi * ell**2)


def magnetic_expectation(operator_image):
    # gaussian is strictly positive for real x,y and ell>0. The quotient
    # is polynomial for the differential operators used in these checks.
    polynomial = sp.Poly(sp.expand(sp.simplify(operator_image / gaussian)), x, y)
    result = 0
    for powers, coefficient in polynomial.terms():
        if any(power not in coordinate_moments for power in powers):
            raise AssertionError(f"Unexpected Gaussian moment order: {powers}")
        result += coefficient * coordinate_moments[powers[0]] * coordinate_moments[powers[1]]
    return sp.simplify(result)


for sign in (1, -1):
    def pi_x(expression):
        return -i * hbar * expression.diff(x) + sign * hbar * y * expression / (2 * ell**2)

    def pi_y(expression):
        return -i * hbar * expression.diff(y) - sign * hbar * x * expression / (2 * ell**2)

    mean_x = magnetic_expectation(pi_x(gaussian))
    mean_y = magnetic_expectation(pi_y(gaussian))
    variance_x = magnetic_expectation(pi_x(pi_x(gaussian))) - mean_x**2
    variance_y = magnetic_expectation(pi_y(pi_y(gaussian))) - mean_y**2
    ordered_xy = magnetic_expectation(pi_x(pi_y(gaussian)))
    ordered_yx = magnetic_expectation(pi_y(pi_x(gaussian)))
    cov_xy = sp.simplify((ordered_xy + ordered_yx) / 2 - mean_x * mean_y)
    comm_xy = sp.simplify(ordered_xy - ordered_yx)
    slack_xy = sp.simplify(variance_x * variance_y - cov_xy**2 - (comm_xy / (2 * i))**2)
    check("magnetic Gaussian", f"kinetic moments and saturation for qB sign={sign}",
          sp.Matrix([mean_x, mean_y, variance_x, variance_y, cov_xy, comm_xy,
                     variance_x * variance_y, slack_xy]),
          sp.Matrix([0, 0, hbar**2 / (2 * ell**2), hbar**2 / (2 * ell**2), 0,
                     i * sign * hbar**2 / ell**2, hbar**4 / (4 * ell**4), 0]))

elapsed = perf_counter() - started
print(f"PASS: {sum(counts.values())} exact identities/moment checks; SymPy {sp.__version__}")
for group, count in counts.items():
    print(f"  {group}: {count}")
print(f"Runtime: {elapsed:.3f} s")
print("Scope: general real qubit coefficients, exact spectral ingredients and attaining states, and differential moments of explicit normalizable continuum states.")
print("Not checked: general self-adjoint domains, measurement-disturbance relations, experimental uncertainty, or teaching efficacy.")
