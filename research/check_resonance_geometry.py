"""Exact certificates for resonance-geometry-and-prior-art.md (SymPy).

These verify the algebraic identities, exact examples and attained bounds.
The universal localization and error proofs are in the companion note;
finite examples are not treated as proofs of those inequalities.
No experimental data are used.
"""
from itertools import combinations

import sympy as s


def eq(actual, expected):
    if isinstance(actual, s.MatrixBase):
        assert actual.shape == expected.shape
        assert all(s.simplify(v) == 0 for v in actual - expected), (actual, expected)
    else:
        assert s.simplify(actual - expected) == 0, (actual, expected)


def moments(nodes, weights, maximum):
    return [sum(w * a**k for a, w in zip(nodes, weights))
            for k in range(maximum + 1)]


def gram(mu, degree):
    return s.Matrix(degree + 1, degree + 1, lambda i, j: mu[i + j])


def vandermonde_square_sum(nodes, weights, degree):
    total = s.Integer(0)
    for subset in combinations(range(len(nodes)), degree + 1):
        weight = s.prod(weights[j] for j in subset)
        spacing = s.prod((nodes[j] - nodes[i])**2
                         for i, j in combinations(subset, 2))
        total += weight * spacing
    return total


def polynomial_residual(poly, nodes, weights, x):
    return sum(w * poly.subs(x, a)**2 for a, w in zip(nodes, weights))


def separated_constant(centers):
    return s.Rational(1, 2)**(len(centers) - 1) * min(
        s.prod(abs(c - other) for j, other in enumerate(centers) if j != i)
        for i, c in enumerate(centers))


x = s.symbols('x', real=True)
a, b, c = s.symbols('a b c', real=True)
w1, w2, w3 = s.symbols('w1 w2 w3', positive=True)
nodes, weights = (a, b, c), (w1, w2, w3)
mu = moments(nodes, weights, 4)
v = s.Matrix([[node**k for node in nodes] for k in range(3)])
features = v * s.diag(*[s.sqrt(w) for w in weights])
eq(gram(mu, 2), features * features.T)
for degree in (1, 2):
    eq(gram(mu, degree).det(), vandermonde_square_sum(nodes, weights, degree))

# A four-point, three-feature volume checks a sum over several minors.
nodes4 = list(map(s.Integer, (1, 2, 4, 7)))
weights4 = [s.Rational(w, 10) for w in (1, 2, 3, 4)]
mu4 = moments(nodes4, weights4, 8)
for degree in range(5):
    eq(gram(mu4, degree).det(),
       vandermonde_square_sum(nodes4, weights4, degree))
    assert gram(mu4, degree).rank() == min(degree + 1, len(nodes4))
print('PASS 1: weighted feature Gram identity, Vandermonde-volume sums and ranks')

x0, d, h = s.symbols('x0 d h', real=True)
pair = moments((x0 - d, x0 + d), (s.Rational(1, 2),) * 2, 2)
eq(gram(pair, 1).det(), d**2)
cluster = moments((1, 1 + h, 3), (s.Rational(1, 3),) * 3, 4)
eq(gram(cluster, 2).det(), 4 * h**2 * (2 - h)**2 / 27)
epsilon = s.symbols('epsilon', positive=True)
weak = moments((1, 2, 4), (epsilon, s.Integer(2), s.Integer(3)), 4)
eq(gram(weak, 2).det(), 216 * epsilon)
print('PASS 2: exact squared-spacing collapse and linear weak-weight collapse')

nodes = list(map(s.Integer, (1, 2, 4)))
strengths = list(map(s.Integer, (1, 2, 3)))
raw = moments(nodes, strengths, 6)
normalized = [value / raw[0] for value in raw]
eq(gram(raw, 2).det(), 216)
eq(gram(normalized, 2).det(), 1)
eq(gram(normalized, 3).det(), 0)
assert gram(normalized, 3).rank() == 3
annihilator = (x - 1) * (x - 2) * (x - 4)
coefficient_vector = s.Matrix([s.expand(annihilator).coeff(x, k) for k in range(4)])
eq(gram(normalized, 3) * coefficient_vector, s.zeros(4, 1))
print('PASS 3: determinant 216, normalized determinant 1, and exact support kernel')

g = gram(normalized, 1)
v = s.Matrix(normalized[2:4])
coefficients = -g.inv() * v
orthogonal_poly = x**2 + coefficients[1] * x + coefficients[0]
eta = normalized[4] - (v.T * g.inv() * v)[0]
normalized_weights = [w / sum(strengths) for w in strengths]
eq(eta, s.Rational(36, 53))
eq(eta, gram(normalized, 2).det() / g.det())
eq(eta, polynomial_residual(orthogonal_poly, nodes, normalized_weights, x))
for degree in (0, 1):
    eq(sum(w * node**degree * orthogonal_poly.subs(x, node)
           for node, w in zip(nodes, normalized_weights)), 0)
t0, t1 = s.symbols('t0 t1', real=True)
shift = s.Matrix([t0, t1])
shifted_poly = orthogonal_poly + t0 + t1 * x
eq(polynomial_residual(shifted_poly, nodes, normalized_weights, x),
   eta + (shift.T * g * shift)[0])
print('PASS 4: orthogonal polynomial, Schur residual 36/53 and completed square')

centers = list(map(s.Integer, (1, 3)))
nodes = list(map(s.Integer, (1, 2, 3)))
weights = [s.Rational(49, 100), s.Rational(1, 50), s.Rational(49, 100)]
poly = s.prod(x - center for center in centers)
eta = polynomial_residual(poly, nodes, weights, x)
g_c = separated_constant(centers)
distances = [min(abs(node - center) for center in centers) for node in nodes]
transport_cost = sum(w * distance**2 for w, distance in zip(weights, distances))
outside_mass = sum(w for w, distance in zip(weights, distances) if distance >= 1)
eq(eta, s.Rational(1, 50))
eq(g_c, 1)
eq(transport_cost, eta / g_c**2)
eq(outside_mass, eta)
eq(poly.subs(x, 2)**2, g_c**2 * min(abs(2 - center) for center in centers)**2)
for centers in ((s.Integer(2),), (s.Integer(1), s.Integer(3)),
                (s.Integer(1), s.Integer(2), s.Integer(5))):
    poly_check = s.prod(x - center for center in centers)
    g_check = separated_constant(centers)
    for node in (s.Rational(1, 2), s.Integer(1), s.Rational(3, 2),
                 s.Integer(3), s.Integer(6)):
        distance = min(abs(node - center) for center in centers)
        square = poly_check.subs(x, node)**2
        assert square >= distance**(2 * len(centers))
        assert square >= g_check**2 * distance**2
print('PASS 5: attained 2% tail and Wasserstein-squared cost, with exact point checks')

poly = s.expand((x - 1) * (x - 3))
coefficients = [poly.coeff(x, k) for k in range(3)]
eq(s.Matrix(coefficients), s.Matrix([3, -4, 1]))
moment_error = s.Rational(1, 10**6)
noise_allowance = sum(abs(ci * cj) * moment_error
                      for ci in coefficients for cj in coefficients)
eq(noise_allowance, s.Rational(64, 10**6))
eta_plus = s.Rational(1, 50) + noise_allowance
eq(eta_plus, s.Rational(627, 31250))
eq(100 * eta_plus, s.Rational(1254, 625))

# All coefficient products at fixed i+j have the same alternating sign,
# so this allowed moment-error vector attains the 64 epsilon allowance.
errors = [(-1)**k * moment_error for k in range(5)]
actual_residual_error = sum(ci * cj * errors[i + j]
                            for i, ci in enumerate(coefficients)
                            for j, cj in enumerate(coefficients))
eq(actual_residual_error, noise_allowance)
unit_centers = (s.Rational(1, 4), s.Rational(1, 2), s.Rational(3, 4))
unit_poly = s.Poly(s.prod(x - center for center in unit_centers), x)
coefficient_l1 = sum(abs(value) for value in unit_poly.all_coeffs())
eq(coefficient_l1, s.prod(1 + center for center in unit_centers))
assert coefficient_l1 <= 2**len(unit_centers)
print('PASS 6: exact deterministic moment-error allowance and coefficient amplification')

# Entrywise epsilon can require the full (r+1) epsilon spectral allowance:
# the all-ones error matrix is Hankel and has that exact operator norm.
for degree in range(1, 5):
    error_matrix = moment_error * s.ones(degree + 1)
    eigenvalues = error_matrix.eigenvals()
    assert max(eigenvalues) == (degree + 1) * moment_error
    assert min(eigenvalues) == 0
print('PASS 7: exact worst-case entrywise-to-operator-norm Hankel error factor')
print(f'METRICS: eta=0.02; noisy tail<=2.0064%; noisy W2<={float(s.sqrt(eta_plus)):.11f}')
