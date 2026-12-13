#!/usr/bin/env python3
"""Exact checks for the finite teaching core of chapter 4.

Run from the repository root:
    python research/check_chapter4_core.py

Requires SymPy and the 16-blade Clifford helpers in check_chapter1_core.py.
Importing that module does not execute its tests. All multivector checks
compare all 16 basis coefficients, without numerical sampling or floating
point tolerances. Here field(e, b) takes b=c*B, so both arguments have
electric-field units. The returned energy current s is S/c.

The crossing-angle formulas use one observer, chosen transverse bases,
positive individual amplitudes, and 0 <= phi <= pi. Duality phases describe
instantaneous real fields, not implicit time-harmonic phasors.
The script checks squared invariant identities; those
stated hypotheses select the nonnegative square root. Rest-frame ratios
are interpreted only where both opposing waves are nonzero. Common-field
rigidity additionally uses chapter 3's smoothness and regional hypotheses.

Sandwich identities are polynomial checks. Dividing them by A squared
requires a non-null A; the null sandwich is a different, unnormalized map.
Concrete operator examples take A dimensionless. The exact arbitrary-profile
counterexample distinguishes algebraic field
transformations from simultaneous field-and-coordinate transformations.
The optional three-field, angular/Fourier, and universal-classification
extensions are outside this verification script's scope.
"""

import platform

import sympy as sp

import check_chapter1_core as ga


ONE, ZERO, I = ga.ONE, ga.ZERO, ga.I
G, SIGMA = ga.GAMMA, ga.SIGMA
add, scale, sub, gp = ga.add, ga.scale, ga.subtract, ga.gp
grade, relative = ga.grade, ga.relative
dot3, cross = ga.dot, ga.cross
t, x, y, z = ga.COORDINATES
c, eps = ga.c, ga.eps
IDENTITIES = 0
GROUPS = 0


def check(label, actual, expected=ZERO):
    global IDENTITIES
    residual = [sp.simplify(sp.expand(a - b))
                for a, b in zip(actual, expected)]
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


def field(e, b):
    """Return F=E+I*c*B from e=E and b=c*B."""
    return add(relative(e), gp(I, relative(b)))


def complex_scalar(real, imaginary):
    return add(scale(real, ONE), scale(imaginary, I))


def add3(a, b):
    return tuple(ai + bi for ai, bi in zip(a, b))


def sub3(a, b):
    return tuple(ai - bi for ai, bi in zip(a, b))


def energy(e, b):
    """Return u and s=S/c, both with energy-density units."""
    return eps * (dot3(e, e) + dot3(b, b)) / 2, tuple(
        eps * value for value in cross(e, b))


def invariant(e, b):
    return dot3(e, e) - dot3(b, b), 2 * dot3(e, b)


def sandwich(a, b):
    return gp(gp(a, b), a)


def main():
    print("Chapter 4 exact symbolic verification")
    print(f"Python {platform.python_version()}; SymPy {sp.__version__}")
    print("Convention: Cl(1,3), sigma_1 sigma_2 sigma_3=I, F=E+I c B")

    ea = sp.symbols("Ea_x Ea_y Ea_z", real=True)
    ba = sp.symbols("cBa_x cBa_y cBa_z", real=True)
    eb = sp.symbols("Eb_x Eb_y Eb_z", real=True)
    bb = sp.symbols("cBb_x cBb_y cBb_z", real=True)
    a, b = field(ea, ba), field(eb, bb)
    kr = dot3(ea, eb) - dot3(ba, bb)
    ki = dot3(ea, bb) + dot3(ba, eb)
    k = complex_scalar(kr, ki)
    cross_real = sub3(cross(ea, eb), cross(ba, bb))
    cross_imag = add3(cross(ea, bb), cross(ba, eb))
    cross_bivector = field(cross_real, cross_imag)
    ab, ba_product = gp(a, b), gp(b, a)
    check("full bivector product dot-plus-cross dictionary", ab,
          add(k, gp(I, cross_bivector)))
    check("anticommutator scalar-pseudoscalar sector", add(ab, ba_product), scale(2, k))
    check("commutator sign and factor", sub(ab, ba_product), scale(2, gp(I, cross_bivector)))
    check("product scalar grade", grade(ab, 0), scale(kr, ONE))
    check("product pseudoscalar grade", grade(ab, 4), scale(ki, I))
    check("product bivector grade", grade(ab, 2), gp(I, cross_bivector))
    check("commutator is a spacetime bivector", grade(sub(ab, ba_product), 2), sub(ab, ba_product))
    check("fixed orientation example", sub(gp(SIGMA[0], SIGMA[1]), gp(SIGMA[1], SIGMA[0])),
          scale(2, gp(I, SIGMA[2])))
    passed("bivector product, anticommutator, commutator, and explicit orientation")

    total = add(a, b)
    et, bt = add3(ea, eb), add3(ba, bb)
    pa, qa = invariant(ea, ba)
    pb, qb = invariant(eb, bb)
    pt, qt = invariant(et, bt)
    ua, sa = energy(ea, ba)
    ub, sb = energy(eb, bb)
    ut, st = energy(et, bt)
    mutual_energy = eps * (dot3(ea, eb) + dot3(ba, bb))
    mutual_s = tuple(eps * value for value in add3(cross(ea, bb), cross(eb, ba)))
    check("sum square and mutual anticommutator", gp(total, total),
          add(gp(a, a), gp(b, b), scale(2, k)))
    scalar("sum scalar invariant", pt, pa + pb + 2 * kr)
    scalar("sum pseudoscalar invariant", qt, qa + qb + 2 * ki)
    scalar("energy mutual term", ut, ua + ub + mutual_energy)
    check3("Poynting mutual term divided by c", st, add3(add3(sa, sb), mutual_s))
    scalar("Hermitian overlap real part", sp.re(sum(
        (ei - sp.I * bi) * (ej + sp.I * bj)
        for ei, bi, ej, bj in zip(ea, ba, eb, bb))), mutual_energy / eps)
    passed("superposition invariants, energy interference, and Poynting interference")

    amp1, amp2, amp0 = sp.symbols("A_1 A_2 A_0", positive=True)
    phi, theta1, theta2, delta = sp.symbols("phi theta_1 theta_2 delta", real=True)
    cp, sp_ = sp.cos(phi), sp.sin(phi)
    e1 = (amp1 * sp.cos(theta1), -amp1 * sp.sin(theta1), 0)
    b1 = (amp1 * sp.sin(theta1), amp1 * sp.cos(theta1), 0)
    e2 = (amp2 * cp * sp.cos(theta2), -amp2 * sp.sin(theta2),
          -amp2 * sp_ * sp.cos(theta2))
    b2 = (amp2 * cp * sp.sin(theta2), amp2 * sp.cos(theta2),
          -amp2 * sp_ * sp.sin(theta2))
    f1, f2 = field(e1, b1), field(e2, b2)
    cross_k = complex_scalar(amp1 * amp2 * (cp - 1) * sp.cos(theta1 + theta2),
                            amp1 * amp2 * (cp - 1) * sp.sin(theta1 + theta2))
    u1, s1 = energy(e1, b1)
    u2, s2 = energy(e2, b2)
    ucross, scross = energy(add3(e1, e2), add3(b1, b2))
    check("first crossing field is null", gp(f1, f1))
    check("second crossing field is null", gp(f2, f2))
    scalar("first individual energy", u1, eps * amp1**2)
    scalar("second individual energy", u2, eps * amp2**2)
    check3("first propagation direction", s1, (0, 0, eps * amp1**2))
    check3("second propagation direction", s2, (eps * amp2**2 * sp_, 0, eps * amp2**2 * cp))
    check("crossing invariant phase sum", gp(add(f1, f2), add(f1, f2)), scale(2, cross_k))
    scalar("crossing invariant magnitude squared", cross_k[0]**2 + cross_k[15]**2,
           amp1**2 * amp2**2 * (1 - cp)**2)
    scalar("crossing local energy and phase difference", ucross,
           eps * (amp1**2 + amp2**2 + amp1 * amp2 * (1 + cp) * sp.cos(theta2 - theta1)))
    scalar("crossing proper-energy square", eps**2 * (cross_k[0]**2 + cross_k[15]**2),
           (eps * amp1 * amp2 * (1 - cp))**2)
    # A common duality phase leaves energy and flux invariant (chapter 3).
    # This representative checks the energy identity without redundant
    # expansion of both arbitrary phase angles in a fourth-degree expression.
    e_delta = (amp1 + amp2 * cp * sp.cos(delta), -amp2 * sp.sin(delta),
               -amp2 * sp_ * sp.cos(delta))
    b_delta = (amp2 * cp * sp.sin(delta), amp1 + amp2 * sp.cos(delta),
               -amp2 * sp_ * sp.sin(delta))
    u_delta, s_delta = energy(e_delta, b_delta)
    scalar("crossing energy-flux invariant", u_delta**2 - dot3(s_delta, s_delta),
           eps**2 * amp1**2 * amp2**2 * (1 - cp)**2)
    scalar("nonnegative zero-flow decomposition", u_delta - eps * amp1 * amp2 * (1 - cp),
           eps * (amp1 - amp2)**2
           + 2 * eps * amp1 * amp2 * (1 + cp) * sp.cos(delta / 2)**2)
    passed("arbitrary-angle null crossing, invariant phase sum, and energy phase difference")

    equal_opposed_phase = tuple(sp.simplify(value.subs({amp1: amp0, amp2: amp0, delta: sp.pi}))
                               for value in e_delta)
    equal_opposed_magnetic = tuple(sp.simplify(value.subs({amp1: amp0, amp2: amp0, delta: sp.pi}))
                                  for value in b_delta)
    check3("equal amplitudes opposite phase electric field", equal_opposed_phase,
           (amp0 * (1 - cp), 0, amp0 * sp_))
    check3("equal amplitudes opposite phase magnetic field", equal_opposed_magnetic)
    u_stop, s_stop = energy(equal_opposed_phase, equal_opposed_magnetic)
    check3("zero net local Poynting vector", s_stop)
    scalar("stopped local flow has u equal to chi", u_stop, eps * amp0**2 * (1 - cp))
    check3("zero crossing angle cancels the total electric field",
           tuple(value.subs(phi, 0) for value in equal_opposed_phase))
    scalar("opposite-direction energy has no phase dependence", u_delta.subs(phi, sp.pi),
           eps * (amp1**2 + amp2**2))
    scalar("opposite-direction proper energy", (eps * amp1 * amp2 * (1 - cp)).subs(phi, sp.pi),
           2 * eps * amp1 * amp2)
    passed("equal-amplitude zero-flow anchor and co-/counterpropagating limits")

    plus, minus = sp.symbols("A_plus A_minus", real=True)
    ecounter = (plus + minus, 0, 0)
    bcounter = (0, plus - minus, 0)
    fcounter = field(ecounter, bcounter)
    ucounter, scounter = energy(ecounter, bcounter)
    absplus, absminus = sp.Abs(plus), sp.Abs(minus)
    chicounter = 2 * eps * absplus * absminus
    check("opposite-profile field square", gp(fcounter, fcounter), scale(4 * plus * minus, ONE))
    scalar("opposite-profile energy", ucounter, eps * (plus**2 + minus**2))
    check3("opposite-profile signed energy current", scounter, (0, 0, eps * (plus**2 - minus**2)))
    scalar("opposite-profile proper-energy square", ucounter**2 - dot3(scounter, scounter), chicounter**2)
    scalar("rest-speed denominator", ucounter + chicounter, eps * (absplus + absminus)**2)
    scalar("signed rest-speed formula after cross multiplication",
           scounter[2] * (absplus + absminus),
           (ucounter + chicounter) * (absplus - absminus))
    scalar("signed energy-speed formula after cross multiplication",
           scounter[2] * (plus**2 + minus**2), ucounter * (plus**2 - minus**2))
    substitutions = {plus: 3 * amp0 / 2, minus: amp0 / 2}
    check3("chapter-2 anchor electric field", tuple(sp.sympify(value).subs(substitutions) for value in ecounter),
           (2 * amp0, 0, 0))
    check3("chapter-2 anchor scaled magnetic field", tuple(sp.sympify(value).subs(substitutions) for value in bcounter),
           (0, amp0, 0))
    scalar("chapter-2 anchor energy density", ucounter.subs(substitutions), 5 * eps * amp0**2 / 2)
    scalar("chapter-2 anchor energy current", scounter[2].subs(substitutions), 2 * eps * amp0**2)
    scalar("chapter-2 anchor proper energy", chicounter.subs(substitutions), 3 * eps * amp0**2 / 2)
    scalar("unequal anchor signed energy speed divided by c", (scounter[2] / ucounter).subs(substitutions),
           sp.Rational(4, 5))
    scalar("unequal anchor signed rest speed divided by c", (scounter[2] / (ucounter + chicounter)).subs(substitutions),
           sp.Rational(1, 2))
    passed("signed unequal opposing amplitudes, proper energy, and distinct rest/energy speeds")

    norm_a = dot3(ea, ea) + dot3(ba, ba)
    hnum = complex_scalar(dot3(ea, eb) + dot3(ba, bb), dot3(ea, bb) - dot3(ba, eb))
    obstruction_real = tuple(-value for value in add3(cross(ea, cross_real), cross(ba, cross_imag)))
    obstruction_imag = sub3(cross(ba, cross_real), cross(ea, cross_imag))
    check("Hermitian reconstruction of proportional multiplier",
          sub(scale(norm_a, b), gp(hnum, a)), field(obstruction_real, obstruction_imag))
    ar, ai = sp.symbols("h_real h_imag", real=True)
    h = complex_scalar(ar, ai)
    check("common complex multiplier implies commutation", sub(gp(a, gp(h, a)), gp(gp(h, a), a)))
    em = tuple(ar * ei - ai * bi for ei, bi in zip(ea, ba))
    bm = tuple(ai * ei + ar * bi for ei, bi in zip(ea, ba))
    recovered_numerator = complex_scalar(dot3(ea, em) + dot3(ba, bm), dot3(ea, bm) - dot3(ba, em))
    check("unique proportional multiplier recovery numerator", recovered_numerator, scale(norm_a, h))
    # norm_a>0 at every nonzero field, including null fields. If the
    # commutator vanishes, both cross vectors vanish in the preceding
    # identity, giving a smooth h=hnum/norm_a without a Clifford inverse.
    passed("commutation criterion and smooth multiplier reconstruction including null fields")

    a2 = gp(a, a)
    n_ab = sandwich(a, b)
    check("elementary sandwich identity", n_ab, sub(scale(2, gp(k, a)), gp(a2, b)))
    check("sandwich output is a bivector", grade(n_ab, 2), n_ab)
    check("complex linearity of sandwich", sandwich(a, gp(I, b)), gp(I, n_ab))
    check("sandwich-composition numerator", sandwich(a, n_ab), gp(gp(a2, a2), b))
    check("sandwich-square preservation numerator", gp(n_ab, n_ab), gp(gp(a2, a2), gp(b, b)))
    # For non-null A, A^2 is an invertible scalar-pseudoscalar element.
    # M_A(B)=N_A(B)/A^2; division of these polynomial identities proves
    # M_A(M_A(B))=B and M_A(B)^2=B^2 without numerical field choices.
    axis = SIGMA[2]
    turned = sandwich(axis, b)
    turned_e = (-eb[0], -eb[1], eb[2])
    turned_b = (-bb[0], -bb[1], bb[2])
    check("axis is its own inverse", gp(axis, axis), ONE)
    check("normalized sigma_3 sandwich is a component half-turn", turned, field(turned_e, turned_b))
    check("explicit normalized involution", sandwich(axis, turned), b)
    check("explicit normalized square preservation", gp(turned, turned), gp(b, b))
    passed("sandwich identity, non-null involution, invariant preservation, and component half-turn")

    null_a = add(SIGMA[0], gp(I, SIGMA[1]))
    null_k = scale(sp.Rational(1, 2), add(gp(null_a, b), gp(b, null_a)))
    null_output = sandwich(null_a, b)
    check("null sandwich base", gp(null_a, null_a))
    check("null sandwich output lies on its complex field line", null_output, scale(2, gp(null_k, null_a)))
    check("null sandwich map squared vanishes", sandwich(null_a, null_output))
    check("null sandwich output has zero invariant", gp(null_output, null_output))
    opposite_null = scale(amp0, sub(SIGMA[0], gp(I, SIGMA[1])))
    check("opposite-null sandwich input square", gp(opposite_null, opposite_null))
    check("opposite-null mutual invariant", scale(sp.Rational(1, 2),
          add(gp(null_a, opposite_null), gp(opposite_null, null_a))), scale(2 * amp0, ONE))
    check("null sandwich has the stated nonzero image", sandwich(null_a, opposite_null), scale(4 * amp0, null_a))
    check("null sandwich anchor second application", sandwich(null_a, sandwich(null_a, opposite_null)))
    passed("unnormalized null sandwich: complex rank-one image and nilpotence")

    xi = x - c * t
    profile = sp.Function("h", real=True)(xi)
    profile_prime = sp.diff(profile, x)
    wave = scale(amp0 * profile, add(SIGMA[1], gp(I, SIGMA[2])))
    changed = sandwich(axis, wave)
    changed_e = (0, -amp0 * profile, 0)
    changed_b = (0, 0, amp0 * profile)
    check("arbitrary-profile input is a positive-x vacuum wave", ga.partial(wave))
    check("component-only sandwich field", changed, field(changed_e, changed_b))
    check("component-only sandwich still has null square", gp(changed, changed))
    scalar("component-only electric divergence", ga.divergence(changed_e))
    scalar("component-only magnetic divergence", ga.divergence(changed_b))
    physical_b = tuple(value / c for value in changed_b)
    required_current = tuple(eps * (c**2 * curl_b - sp.diff(ei, t))
                             for ei, curl_b in zip(changed_e, ga.curl(physical_b)))
    expected_current = (0, -2 * eps * c * amp0 * profile_prime, 0)
    faraday = tuple(sp.diff(bi, t) + curl_e for bi, curl_e in zip(physical_b, ga.curl(changed_e)))
    check3("component-only induced electric current", required_current, expected_current)
    check3("component-only Faraday obstruction", faraday, (0, 0, -2 * amp0 * profile_prime))
    expected_trivector = scale(2 * amp0 * profile_prime, gp(gp(G[0], G[1]), G[2]))
    check("component-only vector residual", grade(ga.partial(changed), 1), ga.source(0, expected_current))
    check("component-only trivector residual", grade(ga.partial(changed), 3), expected_trivector)
    check("component-only complete Maxwell residual", ga.partial(changed),
          add(ga.source(0, expected_current), expected_trivector))
    scalar("required current obeys continuity", ga.divergence(expected_current))
    changed_u, changed_s = energy(changed_e, changed_b)
    check3("algebraically turned energy flux", changed_s, (-changed_u, 0, 0))
    rotated_profile = sp.Function("h", real=True)(-x - c * t)
    rotated = scale(amp0 * rotated_profile, sub(gp(I, SIGMA[2]), SIGMA[1]))
    check("field and argument rotated together give a negative-x vacuum wave", ga.partial(rotated))
    rotated_u, rotated_s = energy((0, -amp0 * rotated_profile, 0), (0, 0, amp0 * rotated_profile))
    check3("fully rotated wave energy direction", rotated_s, (-rotated_u, 0, 0))
    passed("component-only differential failure, both residual sectors, and rotated-argument repair")

    print(f"PASS: {IDENTITIES} exact identities in {GROUPS} groups; no numerical sampling.")
    print("Scope: local algebra and Maxwell identities; positivity, nonzero cases, and regional hypotheses remain explicit.")


if __name__ == "__main__":
    main()
