"""Exact and bounded-example checks for temporal control and Debye memory.

The norm estimate in the companion note is an analytic theorem. The finite
matrix examples below check its formulas and signs; they are not its proof or
a claim that arbitrary constitutive matrices admit a well-posed evolution.
"""

import json
import sympy as s


def cross_matrix(a):
    return s.Matrix([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])


def matrix_curl(X):
    return s.Matrix([X[2, 1] - X[1, 2], X[0, 2] - X[2, 0], X[1, 0] - X[0, 1]])


def curl(f, xyz):
    x, y, z = xyz
    return s.Matrix([
        s.diff(f[2], y) - s.diff(f[1], z),
        s.diff(f[0], z) - s.diff(f[2], x),
        s.diff(f[1], x) - s.diff(f[0], y),
    ])


def div(f, xyz):
    return sum(s.diff(f[i], xyz[i]) for i in range(3))


def zero(X):
    return all(s.simplify(v) == 0 for v in X)


tau, x, y, z = s.symbols("tau x y z", real=True)
nu = s.symbols("nu", nonzero=True, real=True)
xyz = s.Matrix([x, y, z])
u = s.Matrix(s.symbols("u1:4", real=True))
v = s.Matrix(s.symbols("v1:4", real=True))
a = s.Matrix(s.symbols("a1:4", real=True))
E0 = cross_matrix(a) / 2
origin = {tau: 0, x: 0, y: 0, z: 0}

# A single temporal frequency has arbitrary real instantaneous nodal slopes.
e = u * s.sin(nu * tau) / nu + cross_matrix(v) * xyz * s.cos(nu * tau) / 2
b = v * s.sin(nu * tau) / nu
assert zero(s.diff(b, tau) - curl(e, xyz))
assert s.simplify(div(b, xyz)) == 0
assert zero(e.subs(origin)) and zero(b.subs(origin))
assert zero(s.diff(e, tau).subs(origin) - u)
assert zero(s.diff(b, tau).subs(origin) - v)

# The source-free affine vacuum example and compact divergence-free states.
ev = tau * a + E0 * xyz
bv = tau * a - E0 * xyz
assert zero(s.diff(bv, tau) - curl(ev, xyz))
assert zero(-s.diff(ev, tau) - curl(bv, xyz))
assert s.simplify(div(ev, xyz)) == 0
assert s.simplify(div(bv, xyz)) == 0
chi = s.Function("chi")
compact_profile = -chi(x*x + y*y + z*z) * E0 * xyz
assert s.simplify(div(compact_profile, xyz)) == 0

# The sufficient quantitative margin is derived in the companion note.
delta = s.symbols("delta", real=True)
av = 2*delta / (1-delta)
au = 4*delta / (1-delta)**2
margin = 1-av-au-av*au
assert s.simplify(margin.subs(delta, s.Rational(1, 10)) - s.Rational(127, 729)) == 0

# Exact rational matrix examples check the initial-data identities themselves.
I = s.eye(3)
S = s.BlockMatrix([[s.zeros(3), I], [-I, s.zeros(3)]]).as_explicit()
dense = s.Matrix(6, 6, lambda i, j: ((3*i + 5*j + i*j) % 5 - 2) / s.Integer(200))
assert sum(t*t for t in dense) <= s.Rational(1, 100)
L = cross_matrix(s.Matrix([s.Rational(1, 50), -s.Rational(1, 40), s.Rational(1, 100)]))
hidden = s.BlockMatrix([[I/20, s.zeros(3)], [L, -I/20]]).as_explicit()
assert sum(t*t for t in hidden) <= s.Rational(1, 100) * 6
matrices = [("vacuum", S), ("dense_small_perturbation", S+dense), ("hidden_perturbation", S+hidden)]
aa = s.Matrix([1, 0, 0])
E00 = cross_matrix(aa)/2
checks = []
for name, K in matrices:
    A, B, C, D = K[:3, :3], K[:3, 3:], K[3:, :3], K[3:, 3:]
    M = -E00
    E = C.inv() * (D-I) * E00
    vv = matrix_curl(E)
    uu = C.inv() * (-D*vv + matrix_curl(A*E+B*M))
    assert zero(C*E+D*M+E00)
    assert zero(C*uu+D*vv-matrix_curl(A*E+B*M))
    assert zero(vv-matrix_curl(E))
    ww = matrix_curl(A*E+B*M)
    affine_e = E*xyz+uu*tau
    affine_b = M*xyz+vv*tau
    affine_d = -E00*xyz+ww*tau
    affine_h = A*affine_e+B*affine_b
    assert zero(affine_d-C*affine_e-D*affine_b)
    assert zero(s.diff(affine_b, tau)-curl(affine_e, xyz))
    assert zero(s.diff(affine_d, tau)-curl(affine_h, xyz))
    assert s.simplify(div(affine_b, xyz)) == 0
    assert s.simplify(div(affine_d, xyz)) == 0
    if name != "vacuum":
        # Frobenius bound is sufficient for the dense example. For hidden,
        # max block norms give ||perturbation||_2 <= |r|+|ell| < 0.1.
        if name == "hidden_perturbation":
            ell_norm_sq = s.Rational(1, 50)**2 + s.Rational(1, 40)**2 + s.Rational(1, 100)**2
            assert ell_norm_sq < s.Rational(1, 20)**2
    assert (vv-aa).dot(vv-aa) <= s.Rational(2, 9)**2
    assert (uu-aa).dot(uu-aa) <= s.Rational(40, 81)**2
    assert uu.dot(vv) >= s.Rational(127, 729)
    checks.append({"case": name, "u_dot_v": str(s.factor(uu.dot(vv))), "numeric_u_dot_v": float(uu.dot(vv))})

# Passive Debye response: all electromagnetic field first-jet entries vanish,
# but the polarization state produces a nonzero displacement derivative.
t, lag, tm = s.symbols("t lag tm", real=True, positive=True)
history = (t/tm)**2*s.exp(t/tm)
assert history.subs(t, 0) == 0
assert s.diff(history, t).subs(t, 0) == 0
z0 = s.integrate(s.exp(-lag/tm) * (lag/tm)**2 * s.exp(-lag/tm) / tm, (lag, 0, s.oo))
assert s.simplify(z0-s.Rational(1, 4)) == 0
zdot0 = -z0/tm
assert s.simplify(zdot0+s.Rational(1, 4)/tm) == 0
ee, edot, zz, zdot = s.symbols("ee edot zz zdot", real=True)
epsinf, deps = s.symbols("epsinf deps", positive=True)
power_minus_storage_and_loss = ee*(epsinf*edot+deps*zdot) - epsinf*ee*edot-deps*zz*zdot-deps*tm*zdot**2
assert s.simplify(power_minus_storage_and_loss.subs(ee, zz+tm*zdot)) == 0

print(json.dumps({
    "status": "all checks passed",
    "single_frequency_real_node": "closed exactly; arbitrary u,v slopes; full phasor nonzero",
    "affine_fields": "vacuum and exact constant-matrix source-free solutions checked",
    "compact_initial_b_and_d": "divergence-free for arbitrary smooth radial cutoff",
    "control_neighborhood": {"operator_radius": "1/10", "v_error_bound": "2/9", "u_error_bound": "40/81", "u_dot_v_lower_bound_per_a_squared": "127/729"},
    "exact_matrix_checks": checks,
    "debye_counterexample": {"electric_value": 0, "electric_time_derivative": 0, "polarization_state_per_p": str(z0), "polarization_derivative_per_p": str(zdot0), "passivity_identity": "exact"},
    "scope": "algebra and conditional initial-data control; no apparatus or general PDE existence simulation"
}, indent=2))
