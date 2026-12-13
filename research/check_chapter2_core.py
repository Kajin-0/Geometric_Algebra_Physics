#!/usr/bin/env python3
"""Exact algebra for chapter 2, using the checked Cl(1,3) blade product.

Run from the repository root:
    python research/check_chapter2_core.py

Requires SymPy and check_chapter1_core.py in this directory. Importing that
module does not execute its tests. Here b denotes c*B, so e and b have the
same SI units; the electric-field normalization and epsilon_0 are retained.

Every asserted multivector equality compares all 16 Clifford coefficients.
Scalar identities are embedded in the scalar coefficient. There are no
sampled fields or floating-point tolerances. Inequalities and physical
interpretations rely on the explicitly stated real-field and timelike-
observer hypotheses; their supporting exact identities are checked here.
"""

import platform

import sympy as sp

import check_chapter1_core as ga


ONE, ZERO, I = ga.ONE, ga.ZERO, ga.I
G = ga.GAMMA
add, scale, sub, gp = ga.add, ga.scale, ga.subtract, ga.gp
grade, reverse = ga.grade, ga.reverse
relative, spatial = ga.relative, ga.spatial_spacetime
dot3, cross = ga.dot, ga.cross
eps, c = ga.eps, ga.c
IDENTITIES = 0
GROUPS = 0


def check(label, actual, expected=ZERO):
    global IDENTITIES
    residual = [sp.simplify(sp.expand(a - b))
                for a, b in zip(actual, expected)]
    failed = [(i, x) for i, x in enumerate(residual) if x != 0]
    if failed:
        raise AssertionError(f"{label}: nonzero (blade mask, coefficient): {failed}")
    IDENTITIES += 1


def scalar(label, actual, expected=0):
    check(label, scale(actual, ONE), scale(expected, ONE))


def passed(label):
    global GROUPS
    GROUPS += 1
    print(f"PASS {GROUPS:02d}: {label}")


def vector(components):
    return add(*(scale(x, basis) for x, basis in zip(components, G)))


def dot4(a, b):
    return gp(a, b)[0]


def field(e, b):
    """b is c times the physical magnetic field."""
    return add(relative(e), gp(I, relative(b)))


def stress(f, a):
    return scale(eps / 2, gp(gp(f, a), reverse(f)))


def invariants(e, b):
    return dot3(e, e) - dot3(b, b), 2 * dot3(e, b)


def energy(e, b):
    """Return u and s=S/c, both with energy-density units."""
    return eps * (dot3(e, e) + dot3(b, b)) / 2, tuple(
        eps * x for x in cross(e, b))


def main():
    print("Chapter 2 exact symbolic verification")
    print(f"Python {platform.python_version()}; SymPy {sp.__version__}")
    print("Convention: Cl(1,3), F=E+I c B, T(a)=epsilon_0 F a reverse(F)/2")

    e = sp.symbols("e_x e_y e_z", real=True)
    b = sp.symbols("b_x b_y b_z", real=True)
    av = sp.symbols("a_0 a_1 a_2 a_3", real=True)
    dv = sp.symbols("d_0 d_1 d_2 d_3", real=True)
    a, d = vector(av), vector(dv)
    f = field(e, b)
    p, q = invariants(e, b)
    qf = add(scale(p, ONE), scale(q, I))
    delta = p**2 + q**2
    u, s = energy(e, b)
    chi2 = eps**2 * delta / 4

    check("bivector grade", grade(f, 2), f)
    check("field square", gp(f, f), qf)
    check("field square scalar part", grade(gp(f, f), 0), scale(p, ONE))
    check("field wedge field", grade(gp(f, f), 4), scale(q, I))
    check("bivector reversion", reverse(f), scale(-1, f))
    check("field-square reversion", reverse(qf), qf)
    inverse_numerator = gp(f, add(scale(p, ONE), scale(-q, I)))
    check("right inverse numerator", gp(f, inverse_numerator), scale(delta, ONE))
    check("left inverse numerator", gp(inverse_numerator, f), scale(delta, ONE))
    z = tuple(ei + sp.I * bi for ei, bi in zip(e, b))
    scalar("complex bilinear invariant", sum(zi**2 for zi in z), p + sp.I * q)
    scalar("positive complex norm", sum(sp.conjugate(zi) * zi for zi in z),
           dot3(e, e) + dot3(b, b))
    passed("F squared, pseudoscalar wedge, two-sided inverse numerator, and complex dictionary")

    E, B = sp.symbols("E b", real=True)
    crossed = field((E, 0, 0), (0, B, 0))
    second_factor = add(scale(E, G[0]), scale(B, G[3]))
    check("orthogonal-field simple factorization", crossed, gp(G[1], second_factor))
    scalar("simple factors orthogonal", dot4(G[1], second_factor))
    check("simple field square", gp(crossed, crossed), scale(E**2 - B**2, ONE))
    check("simple field wedge vanishes", grade(gp(crossed, crossed), 4))
    pure_magnetic = field((0, 0, 0), (0, 0, B))
    check("pure-magnetic simple factorization", pure_magnetic,
          scale(-B, gp(G[1], G[2])))
    A = sp.Symbol("A", positive=True)
    parallel_equal = field((A, 0, 0), (A, 0, 0))
    check("equal parallel fields have nonzero pseudoscalar square",
          gp(parallel_equal, parallel_equal), scale(2 * A**2, I))
    check("equal parallel fields inverse", gp(parallel_equal,
          scale(-1 / (2 * A**2), gp(I, parallel_equal))), ONE)
    passed("constructive simplicity proof and equal-magnitude nonsimple counterexample")

    scalar("cross-product squared identity", dot3(cross(e, b), cross(e, b)),
           dot3(e, e) * dot3(b, b) - dot3(e, b)**2)
    scalar("invariant energy identity", u**2 - dot3(s, s), chi2)
    scalar("energy-speed bound numerator", c**2 * u**2 - dot3(tuple(c*x for x in s),
           tuple(c*x for x in s)), c**2 * chi2)
    ef = tuple(sp.Function("E_" + axis)(*ga.COORDINATES) for axis in "xyz")
    bf = tuple(sp.Function("B_" + axis)(*ga.COORDINATES) for axis in "xyz")
    jf = tuple(sp.Function("j_" + axis)(*ga.COORDINATES) for axis in "xyz")
    uf = eps * (dot3(ef, ef) + c**2 * dot3(bf, bf)) / 2
    sf = tuple(eps * c**2 * x for x in cross(ef, bf))
    ampere_residual = tuple(sp.diff(ei, ga.t) - c**2 * ci + ji / eps
                             for ei, ci, ji in zip(ef, ga.curl(bf), jf))
    faraday_residual = tuple(sp.diff(bi, ga.t) + ci
                            for bi, ci in zip(bf, ga.curl(ef)))
    scalar("Poynting identity with exact Maxwell residuals",
           sp.diff(uf, ga.t) + ga.divergence(sf) + dot3(jf, ef),
           eps * dot3(ef, ampere_residual) + eps * c**2 * dot3(bf, faraday_residual))
    passed("energy identity, flux bound numerator, and sourced Poynting theorem")

    ta = stress(f, a)
    check("stress sandwich is a spacetime vector", grade(ta, 1), ta)
    check("stress sandwich is fixed by reversion", reverse(ta), ta)
    check("laboratory energy and flux", stress(f, G[0]),
          add(scale(u, G[0]), spatial(s)))
    scalar("Lorentz self-adjointness", dot4(a, stress(f, d)), dot4(stress(f, a), d))
    stress_spatial_block = sp.Matrix(3, 3,
        lambda i, j: eps * (e[i] * e[j] + b[i] * b[j]) - u * int(i == j))
    expected_ta = vector((u * av[0] - dot3(s, av[1:]),
        *(s[i] * av[0] + sum(stress_spatial_block[i, j] * av[j + 1]
                             for j in range(3)) for i in range(3))))
    check("full mixed stress map components", ta, expected_ta)
    scalar("trace-free stress map", sum(stress(f, G[i])[1 << i] for i in range(4)))
    check("pseudoscalar moves through vector with sign reversal", gp(qf, a),
          gp(a, add(scale(p, ONE), scale(-q, I))))
    check("Rainich composition identity", stress(f, ta), scale(chi2, a))
    scalar("stress norm identity", dot4(ta, ta), chi2 * dot4(a, a))
    passed("stress map, component signs, Lorentz self-adjointness, and T squared")

    chi = sp.Symbol("chi", positive=True)
    nraw = add(stress(f, G[0]), scale(chi, G[0]))
    check("rest-observer numerator", nraw,
          add(scale(u + chi, G[0]), spatial(s)))
    check("rest eigenvector residual", sub(stress(f, nraw), scale(chi, nraw)),
          scale(chi2 - chi**2, G[0]))
    scalar("rest numerator norm with explicit constraint",
           dot4(nraw, nraw) - 2 * chi * (u + chi), chi2 - chi**2)
    def pp(v):
        return scale(1 / (2 * chi), add(scale(chi, v), stress(f, v)))
    def pm(v):
        return scale(1 / (2 * chi), sub(scale(chi, v), stress(f, v)))
    check("projectors sum to identity", add(pp(a), pm(a)), a)
    check("positive projector idempotence residual", sub(pp(pp(a)), pp(a)),
          scale((chi2 - chi**2) / (4 * chi**2), a))
    check("negative projector idempotence residual", sub(pm(pm(a)), pm(a)),
          scale((chi2 - chi**2) / (4 * chi**2), a))
    check("complementary projector residual", pp(pm(a)),
          scale((chi**2 - chi2) / (4 * chi**2), a))
    observer_energy = dot4(a, ta)
    observer_flux = sub(ta, scale(observer_energy, a))
    scalar("observer flux orthogonality under unit constraint",
           dot4(observer_flux, a), observer_energy * (1 - dot4(a, a)))
    scalar("observer energy lower-bound identity under unit constraint",
           dot4(observer_flux, observer_flux) - (chi2 - observer_energy**2),
           (dot4(a, a) - 1) * (chi2 + observer_energy**2))
    passed("rest observer, projectors, and minimal-energy identity with constraints explicit")

    anchor = field((2 * A, 0, 0), (0, A, 0))
    anchor_u, anchor_s = energy((2 * A, 0, 0), (0, A, 0))
    anchor_chi = 3 * eps * A**2 / 2
    scalar("anchor energy", anchor_u, 5 * eps * A**2 / 2)
    scalar("anchor flux", anchor_s[2], 2 * eps * A**2)
    check("anchor invariant", gp(anchor, anchor), scale(3 * A**2, ONE))
    scalar("anchor proper energy identity", anchor_u**2 - dot3(anchor_s, anchor_s),
           anchor_chi**2)
    scalar("anchor energy-flow speed", c * anchor_s[2] / anchor_u, 4 * c / 5)
    scalar("anchor rest-boost speed", c * anchor_s[2] / (anchor_u + anchor_chi), c / 2)
    w = scale(1 / sp.sqrt(3), add(scale(2, G[0]), G[3]))
    zp = scale(1 / sp.sqrt(3), add(G[0], scale(2, G[3])))
    scalar("anchor rest observer unit", dot4(w, w), 1)
    scalar("anchor companion spatial axis unit", dot4(zp, zp), -1)
    scalar("anchor observer-axis orthogonality", dot4(w, zp))
    check("anchor normalized construction", nraw_from_anchor := add(stress(anchor, G[0]),
          scale(anchor_chi, G[0])), scale(sp.sqrt(2 * anchor_chi * (anchor_u + anchor_chi)), w))
    check("anchor field is pure electric in rest frame", anchor,
          scale(sp.sqrt(3) * A, gp(G[1], w)))
    check("anchor observer is eigenvector", stress(anchor, w), scale(anchor_chi, w))
    passed("crossed-field anchor: energy speed 4c/5, rest speed c/2, and pure-electric rest field")

    eta = sp.Symbol("eta", real=True)
    parallel = field((E, 0, 0), (B, 0, 0))
    parallel_chi = eps * (E**2 + B**2) / 2
    for i in range(4):
        check(f"parallel rest-frame stress direction {i}", stress(parallel, G[i]),
              scale(parallel_chi if i < 2 else -parallel_chi, G[i]))
    waxis = add(scale(sp.cosh(eta), G[0]), scale(sp.sinh(eta), G[1]))
    scalar("axis-boosted observer unit", dot4(waxis, waxis), 1)
    check("all axis boosts are rest observers", stress(parallel, waxis),
          scale(parallel_chi, waxis))
    pe_u, pe_s = energy((A, 0, 0), (0, 0, 0))
    scalar("pure electric positive energy", pe_u, eps * A**2 / 2)
    scalar("pure electric zero flux", dot3(pe_s, pe_s))
    pm_u, pm_s = energy((0, 0, 0), (0, A, 0))
    scalar("pure magnetic positive energy", pm_u, eps * A**2 / 2)
    scalar("pure magnetic zero flux", dot3(pm_s, pm_s))
    eq_u, eq_s = energy((A, 0, 0), (A, 0, 0))
    scalar("equal parallel proper energy", eq_u, eps * A**2)
    scalar("equal parallel zero flux", dot3(eq_s, eq_s))
    passed("pure-field contrasts and nonunique rest observers along a common field axis")

    null_f = field((A, 0, 0), (0, A, 0))
    ell = add(G[0], G[3])
    null_u = eps * A**2
    check("nonzero null field square", gp(null_f, null_f))
    check("null stress dyad", stress(null_f, a), scale(null_u * dot4(ell, a), ell))
    check("null stress is nonzero", stress(null_f, G[0]), scale(null_u, ell))
    check("null stress square vanishes", stress(null_f, stress(null_f, a)))
    beta = sp.Symbol("beta", real=True)
    wave_observer = scale(1 / sp.sqrt(1 - beta**2), add(G[0], scale(beta, G[3])))
    scalar("wave-direction boost unit identity", dot4(wave_observer, wave_observer), 1)
    scalar("null-wave observer energy Doppler ratio",
           dot4(wave_observer, stress(null_f, wave_observer)),
           null_u * (1 - beta) / (1 + beta))
    scalar("null-wave energy infimum",
           sp.limit(null_u * (1 - beta) / (1 + beta), beta, 1, dir="-"))
    check("zero field stress", stress(ZERO, a))
    check("zero field square", gp(ZERO, ZERO))
    passed("null field: rank-one stress, no finite rest energy minimum, and zero-field exception")

    # For a boost along the Poynting direction, 0<=beta<1. These formulas
    # exhibit the exact distinction between flux/density speed and boost.
    boost_u = chi * (1 + beta**2) / (1 - beta**2)
    boost_s = 2 * chi * beta / (1 - beta**2)
    scalar("boost energy invariant", boost_u**2 - boost_s**2, chi**2)
    scalar("flux-density versus boost speed", boost_s / boost_u, 2 * beta / (1 + beta**2))
    scalar("rest construction recovers boost", boost_s / (boost_u + chi), beta)
    scalar("speed example", (2 * beta / (1 + beta**2)).subs(beta, sp.Rational(1, 2)),
           sp.Rational(4, 5))
    passed("energy-flow diagnostic versus the particular rest-boost velocity")

    print(f"SUCCESS: {GROUPS} groups; {IDENTITIES} exact multivector identities; all 16 coefficients checked per identity.")
    print("Non-null rest construction assumes chi>0 and chi^2=epsilon_0^2(p^2+q^2)/4.")
    print("Observer arguments assume future unit timelike vectors; null-wave boost has |beta|<1.")
    print("No floating-point sampling, empirical validation, or global radiation criterion is asserted.")


if __name__ == "__main__":
    main()
