"""Exact checks for memory-identifiability-scope.md.

Run with Python 3 and SymPy. These checks concern algebraic identities and
explicit counterfamilies; they do not simulate laboratory identifiability.
"""

import sympy as sp


def cross_matrix(v):
    x, y, z = v
    return sp.Matrix([[0, -z, y], [z, 0, -x], [-y, x, 0]])


def assert_zero(expr):
    if isinstance(expr, sp.MatrixBase):
        assert all(sp.simplify(entry) == 0 for entry in expr)
    else:
        assert sp.simplify(expr) == 0


a, b, gamma, eta = sp.symbols("a b gamma eta", positive=True)
om = sp.Matrix(sp.symbols("ox oy oz", real=True))
p = sp.Matrix(sp.symbols("px py pz", real=True))
v = sp.Matrix(sp.symbols("vx vy vz", real=True))
e = sp.Matrix(sp.symbols("ex ey ez", real=True))
vp = sp.Matrix(sp.symbols("vpx vpy vpz", real=True))
vpp = sp.Matrix(sp.symbols("vppx vppy vppz", real=True))
ep = sp.Matrix(sp.symbols("epx epy epz", real=True))
I3 = sp.eye(3)
G = gamma * I3 + cross_matrix(om)

# Geometry, exact operator norm, and original ODE state reconstruction.
assert_zero(G.T * G - ((gamma**2 + om.dot(om)) * I3 - om * om.T))
assert_zero(v.dot(cross_matrix(om) * v))
p_reconstructed = (b * e - vp - G * v) / a
assert_zero(vp + G * v + a * p_reconstructed - b * e)

# Input-output consistency: differentiated equation implies P'=V.
p_reconstructed_derivative = (b * ep - vpp - G * vp) / a
assert_zero(
    p_reconstructed_derivative.subs(
        dict(zip(vpp, b * ep - G * vp - a * v)), simultaneous=True
    )
    - v
)

# The material-energy identity, including the driven case.
acceleration = b * e - G * v - a * p
energy_derivative = (v.dot(acceleration) + a * p.dot(v)) / b
assert_zero(energy_derivative - (e.dot(v) - gamma * v.dot(v) / b))

# Modified-energy derivative used in the class-uniform relaxation bound.
zero_acceleration = -G * v - a * p
modified_derivative = (
    -gamma * v.dot(v)
    + eta * (v.dot(v) + p.dot(zero_acceleration))
    + eta * gamma * p.dot(v)
) / b
claimed_modified_derivative = -(
    (gamma - eta) * v.dot(v)
    + eta * a * p.dot(p)
    + eta * p.dot(cross_matrix(om) * v)
) / b
assert_zero(modified_derivative - claimed_modified_derivative)

# The lower comparison is a completed square plus a positive P term.
energy = (v.dot(v) + a * p.dot(p)) / (2 * b)
modified = energy + eta * p.dot(v) / b + eta * gamma * p.dot(p) / (2 * b)
assert_zero(
    modified - (1 - eta / gamma) * energy
    - eta * gamma * (p + v / gamma).dot(p + v / gamma) / (2 * b)
    - eta * a * p.dot(p) / (2 * b * gamma)
)

amin, gmin, omax = sp.symbols("amin gmin omax", positive=True)
eta_choice = gmin * amin / (2 * amin + omax**2)
assert_zero(eta_choice * (1 + omax**2 / (2 * amin)) - gmin / 2)

# Liouville's determinant formula gives exp(T tr A), never zero.
A = sp.BlockMatrix([[sp.zeros(3), I3], [-a * I3, -G]]).as_explicit()
assert_zero(sp.trace(A) + 3 * gamma)

# Full-tensor unknown-background reconstruction for a z-directed axis.
eps, z, omega, Om = sp.symbols("eps z omega Om", nonzero=True)
N = cross_matrix(sp.Matrix([0, 0, 1]))
q = z**2 - omega**2 * Om**2
ss = eps + b * z / q
tt = -b * omega**2 * Om**2 / (z * q)
hh = sp.I * b * omega * Om / q
Y = ss * I3 + tt * sp.diag(0, 0, 1) + hh * N
assert_zero((z * I3 - sp.I * omega * Om * N) * (Y - eps * I3) - b * I3)
assert_zero(ss - hh**2 / tt - eps)
Ysk = (Y - Y.T) / 2
assert_zero(-sp.trace(Ysk * Ysk) / 2 - hh**2)

# Distinct passive Lorentz models have exactly the same one-frequency chi.
scale = sp.symbols("scale", positive=True)
z_model = a - omega**2 - sp.I * gamma * omega
inverse_chi = (z_model * I3 - sp.I * omega * cross_matrix(om)) / b
scaled_inverse = inverse_chi.subs(
    {
        a: omega**2 + scale * (a - omega**2),
        b: scale * b,
        gamma: scale * gamma,
        om[0]: scale * om[0],
        om[1]: scale * om[1],
        om[2]: scale * om[2],
    },
    simultaneous=True,
)
assert_zero(scaled_inverse - inverse_chi)

# Passivity and finite-history coincidence for the exact delay counterfamily.
r, sigma = sp.symbols("r sigma", real=True)
w = sp.Matrix(sp.symbols("wx wy wz", real=True))
wd = sp.Matrix(sp.symbols("wdx wdy wdz", real=True))
input_field = w - r * wd
output_current = sigma * (w + r * wd)
assert_zero(input_field.dot(output_current) - sigma * (w.dot(w) - r**2 * wd.dot(wd)))
delay_storage_derivative = sigma * r**2 * (w.dot(w) - wd.dot(wd))
assert_zero(
    input_field.dot(output_current) - delay_storage_derivative
    - sigma * (1 - r**2) * w.dot(w)
)
delay_symbol = sp.symbols("delay_symbol")
finite_impulse_series = 1 + 2 * sum(r**k * delay_symbol**k for k in range(1, 7))
assert_zero(
    sp.series((1 + r * delay_symbol) / (1 - r * delay_symbol), delay_symbol, 0, 7).removeO()
    - finite_impulse_series
)

print("PASS: state reconstruction and differentiated-law sufficiency")
print("PASS: gyroscopic norm and exact material-energy identity")
print("PASS: modified-energy identities and uniform-rate coefficient")
print("PASS: finite-time propagator trace / determinant exponent")
print("PASS: unknown-background full-tensor reconstruction")
print("PASS: one-frequency passive scaling ambiguity")
print("PASS: passive delay counterfamily and finite-record agreement")
