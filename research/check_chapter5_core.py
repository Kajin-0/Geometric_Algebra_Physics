#!/usr/bin/env python3
"""Exact checks for the finite teaching core of chapter 5.

Run from the repository root:
    python research/check_chapter5_core.py

Requires SymPy and the existing 16-blade Cl(1,3) helpers in
check_chapter1_core.py. Importing that module does not run its tests.
Every multivector equality compares all 16 coefficients. No sampled
fields, floating-point tolerances, or geometric-algebra package are used.

Coordinate derivatives use x^0=c*t, so d_0=(1/c)*d_t. Brackets are full
commutators. W_mu=(d_mu R)*reverse(R), Omega_mu=2*W_mu, and the rotor-frame
derivative is D_mu=d_mu-[W_mu, .]. The general connection convention is
D_mu=d_mu+[A_mu, .]; thus a pure rotor has A_mu=-W_mu.

The general curvature check uses arbitrary bivector connection functions
and an arbitrary 16-component field in one commuting coordinate pair.
A two-angle, noncommuting rotor separately checks flatness by cancellation
of nonzero derivative and commutator terms. Second-derivative statements
assume C^2 fields and rotors. No converse about global frames, coordinate
Jacobians, or physical gravity is inferred from these local identities.

All rotor angles are dimensionless. kappa and lambda have inverse-length
units, omega has inverse-time units, and field amplitudes have electric-
field units. A connection coefficient has inverse-length units when
x^0=c*t; its curvature has inverse-length-squared units.
"""

import platform

import sympy as sp

import check_chapter1_core as ga


ONE, ZERO, I = ga.ONE, ga.ZERO, ga.I
G, SIGMA, RECIPROCAL = ga.GAMMA, ga.SIGMA, ga.RECIPROCAL
add, scale, sub, gp = ga.add, ga.scale, ga.subtract, ga.gp
grade, reverse, relative = ga.grade, ga.reverse, ga.relative
dot3 = ga.dot
t, x, y, z = ga.COORDINATES
c, eps = ga.c, ga.eps
QX, QY, QZ = (gp(I, basis) for basis in SIGMA)
IDENTITIES = 0
GROUPS = 0


def check(label, actual, expected=ZERO):
    global IDENTITIES
    residual = [sp.simplify(sp.expand(a - b))
                for a, b in zip(actual, expected)]
    # Generic half-angle products can leave an exact zero in mixed
    # cos(theta)^2 / cos(2*theta) form after the first simplification.
    residual = [sp.simplify(sp.expand(sp.expand_trig(value))) if value != 0 else value
                for value in residual]
    # Hyperbolic half angles and products of different rotor angles may
    # need one common exponential basis for exact cancellation.
    residual = [sp.simplify(sp.expand(value.rewrite(sp.exp)))
                if value != 0 and value.has(sp.sin, sp.cos, sp.sinh, sp.cosh) else value
                for value in residual]
    failures = [(mask, value) for mask, value in enumerate(residual)
                if value != 0]
    if failures:
        raise AssertionError(f"{label}: nonzero (blade mask, coefficient): {failures}")
    IDENTITIES += 1


def scalar(label, actual, expected=0):
    check(label, scale(actual, ONE), scale(expected, ONE))


def check3(label, actual, expected=(0, 0, 0)):
    check(label, relative(actual), relative(expected))


def passed(label):
    global GROUPS
    GROUPS += 1
    print(f"PASS {GROUPS:02d}: {label}")


def clean(a):
    return tuple(sp.trigsimp(sp.expand(value)) for value in a)


def bracket(a, b):
    return sub(gp(a, b), gp(b, a))


def rotor(angle, plane=QZ):
    """Spatial rotor exp(-angle*plane/2), with plane squared equal to -1."""
    return add(scale(sp.cos(angle / 2), ONE), scale(-sp.sin(angle / 2), plane))


def rotate(r, value):
    return gp(gp(r, value), reverse(r))


def d(mu, value):
    return scale(1 / c if mu == 0 else 1, ga.diff(value, ga.COORDINATES[mu]))


def frame_d(mu, value, w):
    return sub(d(mu, value), bracket(w[mu], value))


def connection_d(coordinate, value, connection):
    return add(ga.diff(value, coordinate), bracket(connection, value))


def field(e, b=(0, 0, 0)):
    """The second argument is c times the physical magnetic field."""
    return add(relative(e), gp(I, relative(b)))


def arbitrary_multivector(name, coordinates):
    return tuple(sp.Function(f"{name}_{mask}")(*coordinates) for mask in range(16))


def arbitrary_bivector(name, coordinates):
    return tuple(sp.Function(f"{name}_{mask}")(*coordinates)
                 if mask.bit_count() == 2 else sp.S.Zero for mask in range(16))


def main():
    print("Chapter 5 exact symbolic verification")
    print(f"Python {platform.python_version()}; SymPy {sp.__version__}")
    print("Convention: Cl(1,3), x^0=c*t, full commutator, D=d-[W,.], A=-W")

    theta0, rapidity = sp.symbols("theta_0 eta", real=True)
    r0 = rotor(theta0)
    check("rotation plane orientation", QZ, gp(SIGMA[0], SIGMA[1]))
    check("rotation plane square", gp(QZ, QZ), scale(-1, ONE))
    check("rotation plane reversion", reverse(QZ), scale(-1, QZ))
    check("rotor normalization on the right", gp(r0, reverse(r0)), ONE)
    check("rotor normalization on the left", gp(reverse(r0), r0), ONE)
    check("positive active x-axis rotation", rotate(r0, SIGMA[0]),
          add(scale(sp.cos(theta0), SIGMA[0]), scale(sp.sin(theta0), SIGMA[1])))
    check("positive active y-axis rotation", rotate(r0, SIGMA[1]),
          add(scale(-sp.sin(theta0), SIGMA[0]), scale(sp.cos(theta0), SIGMA[1])))
    check("rotation fixes its axis", rotate(r0, SIGMA[2]), SIGMA[2])
    check("spatial rotation fixes the laboratory time vector", rotate(r0, G[0]), G[0])
    check("two-pi rotor is minus one", rotor(2 * sp.pi), scale(-1, ONE))
    generic = tuple(sp.symbols("X_0:16", real=True))
    check("two-pi conjugation returns every multivector", rotate(rotor(2 * sp.pi), generic), generic)
    check("rotor conjugation respects reversion", reverse(rotate(r0, generic)), rotate(r0, reverse(generic)))
    vv = sp.symbols("v_0 v_1 v_2 v_3", real=True)
    vector = add(*(scale(value, basis) for value, basis in zip(vv, G)))
    check("spatial rotor preserves the Lorentz vector norm", gp(rotate(r0, vector), rotate(r0, vector)), gp(vector, vector))
    boost = add(scale(sp.cosh(rapidity / 2), ONE), scale(sp.sinh(rapidity / 2), SIGMA[0]))
    check("boost rotor normalization", gp(boost, reverse(boost)), ONE)
    check("boost of future time basis", rotate(boost, G[0]),
          add(scale(sp.cosh(rapidity), G[0]), scale(sp.sinh(rapidity), G[1])))
    check("boost preserves the Lorentz vector norm", gp(rotate(boost, vector), rotate(boost, vector)), gp(vector, vector))
    passed("rotor orientation, half-angle, reversion, double cover, and Lorentz norm")

    theta = sp.Function("theta", real=True)(*ga.COORDINATES)
    r = rotor(theta)
    xx = arbitrary_multivector("X", ga.COORDINATES)
    xp = clean(rotate(r, xx))
    w = tuple(scale(-sp.diff(theta, coordinate) / (2 * c if mu == 0 else 2), QZ)
              for mu, coordinate in enumerate(ga.COORDINATES))
    for mu in range(4):
        check(f"rotor logarithmic derivative W_{mu}", gp(d(mu, r), reverse(r)), w[mu])
        check(f"local rotor product rule {mu}", d(mu, xp),
              add(rotate(r, d(mu, xx)), bracket(w[mu], xp)))
        check(f"frame derivative covariance {mu}", frame_d(mu, xp, w), rotate(r, d(mu, xx)))
    check("connection generator is a bivector", grade(w[0], 2), w[0])
    check("connection generator reverses sign", reverse(w[0]), scale(-1, w[0]))
    passed("local product rule and covariant derivative on an arbitrary multivector")

    coefficients = sp.symbols("q_0 q_1 q_2 q_3", real=True)
    arbitrary_basis_combination = add(*(scale(value, basis) for value, basis in zip(coefficients, RECIPROCAL)))
    transformed_basis_combination = clean(rotate(r, arbitrary_basis_combination))
    for mu in range(4):
        check(f"covariantly constant reciprocal frame for derivative {mu}",
              frame_d(mu, transformed_basis_combination, w))
    ff = grade(xx, 2)
    fp = clean(rotate(r, ff))
    rotated_reciprocal = tuple(clean(rotate(r, basis)) for basis in RECIPROCAL)
    covariant_field_derivatives = tuple(clean(frame_d(mu, fp, w)) for mu in range(4))
    transformed_operator = add(*(gp(basis, derivative)
                                 for basis, derivative in zip(rotated_reciprocal, covariant_field_derivatives)))
    check("contracted Maxwell representation covariance", transformed_operator, rotate(r, ga.partial(ff)))
    check("local Lorentz rotation preserves both field invariants", gp(fp, fp), gp(ff, ff))
    passed("reciprocal frame compatibility and full Maxwell-operator covariance")

    amplitude = sp.Symbol("E_0", positive=True)
    kappa, lam, omega = sp.symbols("kappa lambda omega", real=True)
    length = sp.Symbol("L", positive=True)
    constant_field = scale(amplitude, SIGMA[0])
    rz = rotor(kappa * z)
    ez = (amplitude * sp.cos(kappa * z), amplitude * sp.sin(kappa * z), 0)
    fz = field(ez)
    wz = (ZERO, ZERO, ZERO, scale(-kappa / 2, QZ))
    check("spatial-twist field components", rotate(rz, constant_field), fz)
    check("spatial-twist Omega_z", scale(2, gp(d(3, rz), reverse(rz))), scale(-kappa, QZ))
    check("spatial-twist covariant derivative vanishes", frame_d(3, fz, wz))
    scalar("spatial-twist inferred charge density", eps * ga.divergence(ez))
    check("spatial-twist electric-source residual vanishes", grade(ga.partial(fz), 1))
    check3("spatial-twist Faraday residual", ga.curl(ez), tuple(-kappa * value for value in ez))
    expected_twist_residual = gp(G[0], gp(I, relative(tuple(-kappa * value for value in ez))))
    check("spatial-twist full Maxwell residual", ga.partial(fz), expected_twist_residual)
    check("spatial-twist residual is entirely trivector", grade(ga.partial(fz), 3), ga.partial(fz))
    check("spatial-twist field square", gp(fz, fz), scale(amplitude**2, ONE))
    scalar("spatial-twist energy density", eps * dot3(ez, ez) / 2, eps * amplitude**2 / 2)
    passed("spatial twist: fixed invariants and zero electric sources but nonzero Faraday residual")

    rt = rotor(omega * t)
    et = (amplitude * sp.cos(omega * t), amplitude * sp.sin(omega * t), 0)
    ft = field(et)
    wt = (scale(-omega / (2 * c), QZ), ZERO, ZERO, ZERO)
    jt = tuple(-eps * sp.diff(value, t) for value in et)
    check("temporal-rotation field components", rotate(rt, constant_field), ft)
    check("temporal-rotation Omega_0 includes 1/c", scale(2, gp(d(0, rt), reverse(rt))), scale(-omega / c, QZ))
    check("temporal-rotation frame derivative vanishes", frame_d(0, ft, wt))
    scalar("temporal-rotation charge density", eps * ga.divergence(et))
    check3("temporal-rotation physical current", jt,
           (eps * amplitude * omega * sp.sin(omega * t), -eps * amplitude * omega * sp.cos(omega * t), 0))
    check("temporal-rotation sourced Maxwell equation", ga.partial(ft), ga.source(0, jt))
    check("temporal-rotation magnetic residual vanishes", grade(ga.partial(ft), 3))
    scalar("temporal-rotation current magnitude squared", dot3(jt, jt), eps**2 * amplitude**2 * omega**2)
    scalar("temporal-rotation current does no electric work", dot3(jt, et))
    scalar("temporal-rotation current continuity", ga.divergence(jt))
    scalar("temporal-rotation constant energy density", eps * dot3(et, et) / 2, eps * amplitude**2 / 2)
    scalar("temporal-rotation energy time derivative", sp.diff(eps * dot3(et, et) / 2, t))
    passed("temporal rotation: SI current, vanishing magnetic residual, and zero electric work")

    ax = arbitrary_bivector("Ax", (x, y))
    ay = arbitrary_bivector("Ay", (x, y))
    probe = arbitrary_multivector("Probe", (x, y))
    other = arbitrary_multivector("Other", (x, y))
    curvature = add(ga.diff(ay, x), scale(-1, ga.diff(ax, y)), bracket(ax, ay))
    dxdy = connection_d(x, connection_d(y, probe, ay), ax)
    dydx = connection_d(y, connection_d(x, probe, ax), ay)
    check("general covariant product rule", connection_d(x, gp(probe, other), ax),
          add(gp(connection_d(x, probe, ax), other), gp(probe, connection_d(x, other, ax))))
    check("general curvature commutator", sub(dxdy, dydx), bracket(curvature, probe))
    check("curvature of a bivector connection is a bivector", grade(curvature, 2), curvature)
    passed("general connection product rule and curvature on arbitrary multivectors")

    # Noncommuting two-angle rotor: R_z(kappa*x) R_x(lambda*y).
    # Its nonzero Maurer-Cartan terms cancel, rather than vanish separately.
    rxy = gp(rotor(kappa * x), rotor(lam * y, QX))
    wx = scale(-kappa / 2, QZ)
    wy = scale(-lam / 2, add(scale(sp.cos(kappa * x), QX), scale(sp.sin(kappa * x), QY)))
    check("two-angle rotor normalization", gp(rxy, reverse(rxy)), ONE)
    check("two-angle x logarithmic derivative", gp(ga.diff(rxy, x), reverse(rxy)), wx)
    check("two-angle y logarithmic derivative", gp(ga.diff(rxy, y), reverse(rxy)), wy)
    comm_w = scale(kappa * lam / 2,
                   add(scale(sp.sin(kappa * x), QX), scale(-sp.cos(kappa * x), QY)))
    check("two-angle noncommuting connection", bracket(wx, wy), comm_w)
    check("right Maurer-Cartan sign", sub(ga.diff(wy, x), ga.diff(wx, y)), comm_w)
    pure_curvature = add(scale(-1, ga.diff(wy, x)), ga.diff(wx, y), bracket(wx, wy))
    check("two-angle pure-rotor curvature vanishes", pure_curvature)
    # This field tests transport, not a new Maxwell solution. Its mixed
    # second derivative is nonzero, making the covariance check substantive.
    test_e = (amplitude * x**2 / length**2, amplitude * x * y / length**2, 0)
    test_b = (0, 0, amplitude * y**2 / length**2)

    def rotate_components(values):
        vx, vy, vz = values
        rx_y = vy * sp.cos(lam * y) - vz * sp.sin(lam * y)
        rx_z = vy * sp.sin(lam * y) + vz * sp.cos(lam * y)
        return (sp.cos(kappa * x) * vx - sp.sin(kappa * x) * rx_y,
                sp.sin(kappa * x) * vx + sp.cos(kappa * x) * rx_y, rx_z)

    test_field = field(test_e, test_b)
    transformed_test = field(rotate_components(test_e), rotate_components(test_b))
    check("two-angle field composition", rotate(rxy, test_field), transformed_test)
    first_y = clean(connection_d(y, transformed_test, scale(-1, wy)))
    first_x = clean(connection_d(x, transformed_test, scale(-1, wx)))
    second_xy = connection_d(x, first_y, scale(-1, wx))
    second_yx = connection_d(y, first_x, scale(-1, wy))
    rotated_mixed = rotate(rxy, scale(amplitude / length**2, SIGMA[1]))
    check("two-angle second derivative covariance", second_xy, rotated_mixed)
    check("two-angle covariant derivative order commutes", sub(second_xy, second_yx))
    passed("noncommuting two-angle rotor: Maurer-Cartan sign, flatness, and second derivatives")

    independent_ax = scale(kappa / 2, QX)
    independent_ay = scale(kappa / 2, QY)
    independent_k = bracket(independent_ax, independent_ay)
    expected_k = scale(-kappa**2 / 2, QZ)
    visible_probe = scale(amplitude, SIGMA[0])
    blind_probe = scale(amplitude, SIGMA[2])
    check("independent constant connection curvature", independent_k, expected_k)
    check("independent curvature visible to x-directed electric field", bracket(independent_k, visible_probe),
          scale(kappa**2 * amplitude, SIGMA[1]))
    check("independent curvature invisible to z-directed electric field", bracket(independent_k, blind_probe))
    independent_xy = connection_d(x, connection_d(y, visible_probe, independent_ay), independent_ax)
    independent_yx = connection_d(y, connection_d(x, visible_probe, independent_ax), independent_ay)
    check("independent connection derivative-order response", sub(independent_xy, independent_yx),
          scale(kappa**2 * amplitude, SIGMA[1]))
    passed("independent nonflat connection and a field with a blind curvature response")

    print(f"PASS: {IDENTITIES} exact identities in {GROUPS} groups; no numerical sampling.")
    print("Scope: local Clifford/calculus identities; representation changes and active physical changes remain distinct.")


if __name__ == "__main__":
    main()
