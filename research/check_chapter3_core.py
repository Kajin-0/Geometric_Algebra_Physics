#!/usr/bin/env python3
"""Exact checks for the finite teaching core of chapter 3.

Run from the repository root:
    python research/check_chapter3_core.py

Requires SymPy and check_chapter1_core.py in this directory. Importing the
chapter-1 module does not run its tests. Its 16-blade Clifford product is
the only GA implementation used here. Every multivector equality checks
all 16 coefficients; scalar and three-vector equalities are embedded in
that same representation. No numerical fields or tolerances are used.

The magnetic argument of field(e, b) below is b=c*B. Cartesian multiplier
functions a and b may vanish. The polar form is a separate, local check
where a nonzero multiplier admits amplitude and phase coordinates.

The checks establish the algebraic and differential identities. The
connected-region and dense-non-null-set rigidity statements also use
ordinary continuity and connectedness arguments; those are proved in
the chapter, not by this script. Likewise, a transverse polynomial null
field is an exact local/global vacuum example, not a finite-energy beam.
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
c, eps, tau = ga.c, ga.eps, ga.tau
IDENTITIES = 0
GROUPS = 0


def check(label, actual, expected=ZERO):
    global IDENTITIES
    residual = [sp.simplify(sp.expand(a - b))
                for a, b in zip(actual, expected)]
    failed = [(mask, value) for mask, value in enumerate(residual)
              if value != 0]
    if failed:
        raise AssertionError(f"{label}: nonzero (blade mask, coefficient): {failed}")
    IDENTITIES += 1


def scalar(label, actual, expected=0):
    check(label, scale(actual, ONE), scale(expected, ONE))


def check3(label, actual, expected=(0, 0, 0)):
    check(label, relative(actual), relative(expected))


def passed(label):
    global GROUPS
    GROUPS += 1
    print(f"PASS {GROUPS:02d}: {label}")


def vector(components):
    return add(*(scale(value, basis) for value, basis in zip(components, G)))


def field(e, b):
    """Return F=E+I*c*B from electric components e and b=c*B."""
    return add(relative(e), gp(I, relative(b)))


def multiplier(a, b):
    return add(scale(a, ONE), scale(b, I))


def grad(value):
    return ga.partial(scale(value, ONE))


def modulation_gradient(a, b):
    return add(grad(a), gp(grad(b), I))


def rs_residual(zz):
    """Vacuum RS equations: div Z=0 and (1/c) Z_t+i curl Z=0."""
    return ga.divergence(zz), tuple(
        sp.diff(zi, t) / c + sp.I * curl_i
        for zi, curl_i in zip(zz, ga.curl(zz)))


def real_parts(expression):
    """Split an expression whose function derivatives are all real.

    SymPy does not infer that derivatives of these real smooth functions
    with respect to real coordinates are real. Substitute independent
    real jet symbols for that extraction, then restore the derivatives.
    """
    jets = {derivative: sp.Dummy(real=True) for derivative in
            sorted(expression.atoms(sp.Derivative), key=sp.default_sort_key)}
    inverse = {symbol: derivative for derivative, symbol in jets.items()}
    polynomial = expression.xreplace(jets)
    return sp.re(polynomial).xreplace(inverse), sp.im(polynomial).xreplace(inverse)


def main():
    print("Chapter 3 exact symbolic verification")
    print(f"Python {platform.python_version()}; SymPy {sp.__version__}")
    print("Convention: Cl(1,3), F=E+I c B, partial=gamma_0 d_t/c-gamma_i d_i")

    e = sp.symbols("e_x e_y e_z", real=True)
    b = sp.symbols("b_x b_y b_z", real=True)
    f = field(e, b)
    a0, b0, theta0 = sp.symbols("a_0 b_0 theta_0", real=True)
    h0, hb0 = multiplier(a0, b0), multiplier(a0, -b0)
    normh = a0**2 + b0**2
    ep = tuple(a0 * ei - b0 * bi for ei, bi in zip(e, b))
    bp = tuple(b0 * ei + a0 * bi for ei, bi in zip(e, b))
    check("multiplier norm", gp(h0, hb0), scale(normh, ONE))
    check("even multiplier commutes with F", gp(h0, f), gp(f, h0))
    check("Cartesian multiplier electric/magnetic split", gp(h0, f), field(ep, bp))
    for mu in range(4):
        check(f"vector crosses multiplier {mu}", gp(G[mu], h0), gp(hb0, G[mu]))
    r0 = multiplier(sp.cos(theta0), sp.sin(theta0))
    check("global duality rotation split", gp(f, r0),
          field(tuple(ei * sp.cos(theta0) - bi * sp.sin(theta0)
                      for ei, bi in zip(e, b)),
                tuple(ei * sp.sin(theta0) + bi * sp.cos(theta0)
                      for ei, bi in zip(e, b))))
    scalar("unit duality norm", sp.cos(theta0)**2 + sp.sin(theta0)**2, 1)
    scalar("local energy scaling", dot3(ep, ep) + dot3(bp, bp),
           normh * (dot3(e, e) + dot3(b, b)))
    check3("local Poynting-vector scaling", cross(ep, bp),
           tuple(normh * value for value in cross(e, b)))
    check("field-square transformation", gp(gp(h0, f), gp(h0, f)),
          gp(gp(h0, h0), gp(f, f)))
    passed("duality signs, conjugation through vectors, and local quadratic scaling")

    af = sp.Function("a", real=True)(*ga.COORDINATES)
    bf = sp.Function("b", real=True)(*ga.COORDINATES)
    ef = tuple(sp.Function("E_" + axis)(*ga.COORDINATES) for axis in "xyz")
    cf = tuple(sp.Function("cB_" + axis)(*ga.COORDINATES) for axis in "xyz")
    ff = field(ef, cf)
    hf, hbf = multiplier(af, bf), multiplier(af, -bf)
    kf = modulation_gradient(af, bf)
    check("derivative of Cartesian multiplier", ga.partial(hf), kf)
    check("real product rule", ga.partial(scale(af, ff)),
          add(gp(grad(af), ff), scale(af, ga.partial(ff))))
    check("complex product rule", ga.partial(gp(hf, ff)),
          add(gp(kf, ff), gp(hbf, ga.partial(ff))))
    check("constant multiplier product rule", ga.partial(gp(h0, ff)),
          gp(hb0, ga.partial(ff)))
    check("gradient vector grade", grade(kf, 1), grad(af))
    check("gradient trivector grade", grade(kf, 3), gp(grad(bf), I))
    rho, jx, jy, jz = sp.symbols("rho j_x j_y j_z", real=True)
    current = ga.source(rho, (jx, jy, jz))
    check("constant duality source order", gp(hb0, current), gp(current, h0))
    check("transformed electric-source vector", grade(gp(hb0, current), 1),
          scale(a0, current))
    check("transformed source generally has trivector", grade(gp(hb0, current), 3),
          scale(b0, gp(current, I)))
    passed("real and complex product rules, grade separation, and transformed sources")

    alpha = sp.Function("alpha", real=True)(*ga.COORDINATES)
    theta = sp.Function("theta", real=True)(*ga.COORDINATES)
    hp = multiplier(sp.exp(alpha) * sp.cos(theta), sp.exp(alpha) * sp.sin(theta))
    hpb = multiplier(sp.exp(alpha) * sp.cos(theta), -sp.exp(alpha) * sp.sin(theta))
    kp = modulation_gradient(alpha, theta)
    check("polar logarithmic derivative", ga.partial(hp), gp(kp, hp))
    check("polar modulation equation with base residual explicit",
          sub(ga.partial(gp(hp, ff)), gp(hpb, ga.partial(ff))),
          gp(kp, gp(hp, ff)))
    passed("local nonzero polar form and its exact differential equation")

    p = dot3(e, e) - dot3(b, b)
    q = 2 * dot3(e, b)
    delta = p**2 + q**2
    inverse_numerator = gp(f, multiplier(p, -q))
    u = vector(sp.symbols("u_0 u_1 u_2 u_3", real=True))
    v = vector(sp.symbols("v_0 v_1 v_2 v_3", real=True))
    k = add(u, gp(v, I))
    check("general invariant F squared", gp(f, f), multiplier(p, q))
    check("right inverse numerator", gp(f, inverse_numerator), scale(delta, ONE))
    check("left inverse numerator", gp(inverse_numerator, f), scale(delta, ONE))
    check("rigidity polynomial identity", gp(gp(k, f), inverse_numerator), scale(delta, k))
    check("independent real gradient grade", grade(k, 1), u)
    check("independent imaginary gradient grade", grade(k, 3), gp(v, I))
    check("recovery of imaginary gradient", scale(-1, gp(grade(k, 3), I)), v)
    passed("non-null cancellation identity and independent gradient grades")

    amplitude = sp.Symbol("A_0", positive=True)
    ell = add(G[0], G[3])
    f0 = scale(amplitude, add(SIGMA[0], gp(I, SIGMA[1])))
    check("null plane factorization", f0, scale(amplitude, gp(G[1], ell)))
    check("null propagation vector", gp(ell, ell))
    check("null field square", gp(f0, f0))
    check("null field left annihilator", gp(ell, f0))
    check("dual null field left annihilator", gp(gp(ell, I), f0))
    zeta = z - c * t
    aprofile = sp.Function("a_profile", real=True)(zeta)
    bprofile = sp.Function("b_profile", real=True)(zeta)
    hprofile = multiplier(aprofile, bprofile)
    fprofile = gp(hprofile, f0)
    check("retarded-coordinate gradient", grad(zeta), scale(-1, ell))
    check("arbitrary complex retarded profile is vacuum", ga.partial(fprofile))
    check("arbitrary-profile electric and magnetic components", fprofile,
          field((amplitude * aprofile, -amplitude * bprofile, 0),
                (amplitude * bprofile, amplitude * aprofile, 0)))
    check("retarded-profile field remains null including zeros", gp(fprofile, fprofile))
    passed("null factorization and unrestricted real/complex retarded profiles")

    hc = af + sp.I * bf
    zz = (amplitude * hc, sp.I * amplitude * hc, 0)
    transverse = sp.diff(hc, x) + sp.I * sp.diff(hc, y)
    longitudinal = sp.diff(hc, t) / c + sp.diff(hc, z)
    rs_div, rs_evolution = rs_residual(zz)
    scalar("full complex transverse constraint", rs_div, amplitude * transverse)
    check3("full complex evolution constraint", rs_evolution,
           (amplitude * longitudinal, sp.I * amplitude * longitudinal,
            -amplitude * transverse))
    transverse_real, transverse_imag = real_parts(transverse)
    scalar("Cauchy-Riemann real constraint", transverse_real,
           sp.diff(af, x) - sp.diff(bf, y))
    scalar("Cauchy-Riemann imaginary constraint", transverse_imag,
           sp.diff(bf, x) + sp.diff(af, y))
    real_zz = (amplitude * af, sp.I * amplitude * af, 0)
    real_div, real_evolution = rs_residual(real_zz)
    real_div_real, real_div_imag = real_parts(real_div)
    scalar("real multiplier transverse x constraint", real_div_real, amplitude * sp.diff(af, x))
    scalar("real multiplier transverse y constraint", real_div_imag, amplitude * sp.diff(af, y))
    scalar("real multiplier propagation constraint", real_evolution[0],
           amplitude * (sp.diff(af, t) / c + sp.diff(af, z)))
    polar_hc = sp.exp(alpha) * (sp.cos(theta) + sp.I * sp.sin(theta))
    scalar("polar transverse coupling",
           sp.diff(polar_hc, x) + sp.I * sp.diff(polar_hc, y),
           polar_hc * (sp.diff(alpha, x) - sp.diff(theta, y)
                       + sp.I * (sp.diff(theta, x) + sp.diff(alpha, y))))
    scalar("polar propagation coupling", sp.diff(polar_hc, t) / c + sp.diff(polar_hc, z),
           polar_hc * (sp.diff(alpha, t) / c + sp.diff(alpha, z)
                       + sp.I * (sp.diff(theta, t) / c + sp.diff(theta, z))))
    passed("complete plane-null multiplier equations and coupled transverse freedom")

    length = sp.Symbol("L", positive=True)
    holomorphic = multiplier(x / length, y / length)
    fh = gp(holomorphic, f0)
    eh = (amplitude * x / length, -amplitude * y / length, 0)
    bh = (amplitude * y / length, amplitude * x / length, 0)
    check("transverse holomorphic field components", fh, field(eh, bh))
    check("transverse holomorphic multiplier is vacuum", ga.partial(fh))
    scalar("holomorphic electric divergence", ga.divergence(eh))
    scalar("holomorphic magnetic divergence", ga.divergence(bh))
    check3("holomorphic electric curl", ga.curl(eh))
    check3("holomorphic magnetic curl", ga.curl(bh))
    scalar("holomorphic equal magnitudes", dot3(eh, eh), dot3(bh, bh))
    scalar("holomorphic orthogonality", dot3(eh, bh))
    check("holomorphic field is null", gp(fh, fh))
    scalar("holomorphic energy density", eps * (dot3(eh, eh) + dot3(bh, bh)) / 2,
           eps * amplitude**2 * (x**2 + y**2) / length**2)
    wrong_handed = gp(multiplier(x / length, -y / length), f0)
    check("opposite transverse handedness is not vacuum", ga.partial(wrong_handed),
          scale(2 * amplitude / length, ell))
    check("opposite-handed electric source", ga.partial(wrong_handed),
          ga.source(2 * eps * amplitude / length,
                    (0, 0, 2 * eps * c * amplitude / length)))
    passed("holomorphic transverse vacuum example, energy growth, and handedness control")

    fe = scale(amplitude, SIGMA[0])
    efmod = (amplitude * af, 0, 0)
    rhoe = eps * amplitude * sp.diff(af, x)
    je = (-eps * amplitude * sp.diff(af, t), 0, 0)
    residual_e = ga.partial(scale(af, fe))
    magnetic_residual_e = add(
        scale(amplitude * sp.diff(af, y), gp(gp(G[0], G[1]), G[2])),
        scale(amplitude * sp.diff(af, z), gp(gp(G[0], G[1]), G[3])))
    check("pure-electric modulation full source residual", residual_e,
          add(ga.source(rhoe, je), magnetic_residual_e))
    check("pure-electric vector source sector", grade(residual_e, 1), ga.source(rhoe, je))
    check("pure-electric magnetic residual sector", grade(residual_e, 3), magnetic_residual_e)
    check3("pure-electric Faraday residual", ga.curl(efmod),
           (0, amplitude * sp.diff(af, z), -amplitude * sp.diff(af, y)))
    scalar("pure-electric inferred source continuity", sp.diff(rhoe, t) + ga.divergence(je))
    ae = sp.Function("a_electric", real=True)(t, x)
    check("electric-only admissible dependence", grade(ga.partial(scale(ae, fe)), 3))
    passed("real pure-electric modulation, allowed sources, and magnetic obstruction")

    gate = sp.Function("g", real=True)(t / tau)
    gate_t = sp.diff(gate, t)
    gated = scale(gate, f0)
    jgate = (-eps * amplitude * gate_t, 0, 0)
    faraday_gate = (0, amplitude * gate_t / c, 0)
    gate_trivector = scale(amplitude * gate_t / c, gp(gp(G[0], G[1]), G[3]))
    check("time gate electric source sector", grade(ga.partial(gated), 1), ga.source(0, jgate))
    check("time gate magnetic residual sector", grade(ga.partial(gated), 3), gate_trivector)
    check("ordinary electric source cannot remove full gate residual",
          sub(ga.partial(gated), ga.source(0, jgate)), gate_trivector)
    check3("time gate Faraday residual",
           (0, sp.diff(amplitude * gate / c, t), 0), faraday_gate)
    scalar("time gate differentiation scale", gate_t,
           sp.Subs(sp.Derivative(sp.Function("g", real=True)(sp.Symbol("s")), sp.Symbol("s")),
                   sp.Symbol("s"), t / tau) / tau)
    baseline = sp.Function("f_baseline", real=True)(zeta)
    check("arbitrary travelling baseline times time gate",
          ga.partial(scale(gate * baseline, f0)), scale(baseline, ga.partial(gated)))
    passed("time gate electric current and independent Faraday obstruction")

    plus = sp.Function("A_plus", real=True)(z - c * t)
    minus = sp.Function("A_minus", real=True)(z + c * t)
    fplus = scale(plus, add(SIGMA[0], gp(I, SIGMA[1])))
    fminus = scale(minus, sub(SIGMA[0], gp(I, SIGMA[1])))
    check("arbitrary forward profile is vacuum", ga.partial(fplus))
    check("arbitrary backward profile is vacuum", ga.partial(fminus))
    check("independent profile sum is vacuum", ga.partial(add(fplus, fminus)))
    check("counterpropagating overlap invariant", gp(add(fplus, fminus), add(fplus, fminus)),
          scale(4 * plus * minus, ONE))
    check("common-multiplier residual on the sum", ga.partial(gp(hf, add(fplus, fminus))),
          gp(kf, add(fplus, fminus)))
    passed("independent travelling profiles and common-multiplier overlap rigidity")

    print(f"PASS: {IDENTITIES} exact identities in {GROUPS} groups; no numerical sampling.")
    print("Scope: algebra/calculus checks; regional rigidity also requires the chapter's regularity hypotheses.")


if __name__ == "__main__":
    main()
