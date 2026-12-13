"""Exact algebra and constructed examples for resonance-resolution-and-noise.md.

The universal time bounds and continuation argument are proved in the note.
Numerical comparisons here are consistency checks, not sampled proofs.
"""
import json
import math
import sympy as s
import mpmath as mp


def eq(left, right):
    if isinstance(left, s.MatrixBase):
        assert left.shape == right.shape
        assert all(s.simplify(z) == 0 for z in left - right), (left, right)
    else:
        assert s.simplify(left - right) == 0, (left, right)


# 1. Maxwell rank-one feedback and variance as an exterior area.
x = s.symbols('x')
v = s.Matrix([1, 2, 2])
beta = v.dot(v)
n = v / s.sqrt(beta)
aa = s.symbols('a0:3', positive=True)
a0 = s.diag(*aa)
closed = a0 + v * v.T
mean = (v.T * a0 * v)[0] / beta
lam = mean + beta
c = closed*n - lam*n
variance = sum(v[j]**2 * (aa[j]-mean)**2 for j in range(3)) / beta
eq(n.dot(closed*n), lam)
eq(c.dot(c), variance)
eq((closed*n).dot(closed*n) - n.dot(closed*n)**2, variance)
numeric_closed = closed.subs(dict(zip(aa, [1,3,7])))
sus = sum(v[j]**2/(x + [1,3,7][j]) for j in range(3))
eq(1-(v.T*(x*s.eye(3)+numeric_closed).inv()*v)[0], 1/(1+sus))

# 2. Equal doublet has an exact delta-squared transfer contrast.
bb, center, delta, gamma, lap = s.symbols('beta center delta gamma lap', positive=True)
y = lap**2 + gamma*lap + center
pair = (y*y-delta**2)/(y*y+bb*y-delta**2)
single = y/(y+bb)
eq(pair-single, -bb*delta**2/((y+bb)*(y*y+bb*y-delta**2)))

# 3. The 2-node Gaussian measure for a positive 3-node example.
nodes = [s.Integer(2),s.Integer(4),s.Integer(6)]
weights = [s.Rational(1,8),s.Rational(3,4),s.Rational(1,8)]
reduced_nodes = [s.Integer(3),s.Integer(5)]
reduced_weights = [s.Rational(1,2),s.Rational(1,2)]
mom = lambda k: sum(w*a**k for w,a in zip(weights,nodes))
momr = lambda k: sum(w*a**k for w,a in zip(reduced_weights,reduced_nodes))
assert [mom(k) for k in range(4)] == [momr(k) for k in range(4)] == [1,4,17,76]
p = x*x-8*x+15
norm_p = sum(w*p.subs(x,a)**2 for w,a in zip(weights,nodes))
eq(norm_p, 3)
eq(mom(4)-momr(4), norm_p)
jacobi = s.Matrix([[4,1,0],[1,4,s.sqrt(3)],[0,s.sqrt(3),4]])
nn = s.Matrix([s.sqrt(2)/4,s.sqrt(3)/2,s.sqrt(2)/4])
q1 = (s.diag(*nodes)-4*s.eye(3))*nn
q2 = (s.diag(*nodes)*q1-nn-4*q1)/s.sqrt(3)
qq = nn.row_join(q1).row_join(q2)
eq(qq.T*qq,s.eye(3))
eq(qq.T*s.diag(*nodes)*qq,jacobi)
eq(qq.T*(s.diag(*nodes)+nn*nn.T)*qq,jacobi+s.diag(1,0,0))
rr = x*s.eye(3)+jacobi+s.diag(1,0,0)
rr2 = rr[:2,:2]
eq(rr.inv()[0,0]-rr2.inv()[0,0], 3/(rr.det()*rr2.det()))

# 4. Exact jump matching and first mismatch for Gaussian reductions r=1,2,3.
# Starting from h(0)=0, h'(0)=I, use h^(k+2)=-gamma h^(k+1)-A h^k.
def step_jumps(a, strength, damping, order):
    h0, h1 = s.zeros(a.rows), s.eye(a.rows)
    result = [s.Integer(1),s.Integer(0)]
    for k in range(2,order+1):
        result.append(s.expand(-strength*h1[0,0]))
        h0,h1 = h1, -damping*h1-a*h0
    return result

j4 = s.Matrix([[4,1,0,0],[1,5,1,0],[0,1,6,1],[0,0,1,7]])
strength = s.Integer(2)
a4 = j4 + s.diag(strength,0,0,0)
all_jumps = step_jumps(a4,strength,gamma,14)
certificates = []
for r in (1,2,3):
    ar = a4[:r,:r]
    order = 4*r+2
    small = step_jumps(ar,strength,gamma,order)
    for k in range(order):
        eq(all_jumps[k],small[k])
    eq(all_jumps[order]-small[order],-strength)
    # Each bare Jacobi off-diagonal is one, so Delta_r=beta=2.
    certificates.append({'r':r,'first_nonzero_derivative_order':order,'difference':-2})

# 5. Scalar kernel derivatives and convolution factorials in Laplace form.
kk = s.symbols('kappa',positive=True)
res = 1/(lap**2+gamma*lap+kk)
for k in range(7):
    eq(s.diff(res,kk,k),(-1)**k*s.factorial(k)*res**(k+1))
tau, time = s.symbols('tau time',positive=True)
for r in (1,2,3):
    eq(s.integrate(tau**(4*r+1)/s.factorial(4*r+1),(tau,0,time)),
       time**(4*r+2)/s.factorial(4*r+2))
    eq(s.integrate((time-tau)**(4*r+1)*tau/s.factorial(4*r+1),(tau,0,time)),
       time**(4*r+3)/s.factorial(4*r+3))

# 6. Hankel and confluent Vandermonde determinants.
x1,x2,w1,w2 = s.symbols('x1 x2 w1 w2')
mm = [w1*x1**k+w2*x2**k for k in range(4)]
hh = s.Matrix([[mm[i+j] for j in range(2)] for i in range(2)])
jj = s.Matrix(mm).jacobian([w1,x1,w2,x2])
eq(hh.det(),w1*w2*(x2-x1)**2)
eq(jj.det(),w1*w2*(x2-x1)**4)

# 7. Hermite-cardinal inverse for three nontrivial normalized nodes.
xx = [s.Rational(1,5),s.Rational(1,2),s.Rational(4,5)]
ww = [s.Integer(2),s.Integer(3),s.Integer(1)]
rows = []
for j in range(3):
    lj = s.prod((x-xx[i])/(xx[j]-xx[i]) for i in range(3) if i!=j)
    aj = s.expand((1-2*s.diff(lj,x).subs(x,xx[j])*(x-xx[j]))*lj**2)
    bj = s.expand((x-xx[j])*lj**2)
    for i in range(3):
        eq(aj.subs(x,xx[i]),s.Integer(i==j))
        eq(s.diff(aj,x).subs(x,xx[i]),0)
        eq(bj.subs(x,xx[i]),0)
        eq(s.diff(bj,x).subs(x,xx[i]),s.Integer(i==j))
    rows.append([aj.coeff(x,k) for k in range(6)])
    rows.append([bj.coeff(x,k)/ww[j] for k in range(6)])
hermite_inverse=s.Matrix(rows)
design=s.Matrix([[entry for j in range(3) for entry in
                 (xx[j]**k,ww[j]*k*xx[j]**(k-1) if k else s.Integer(0))]
                for k in range(6)])
eq(hermite_inverse*design,s.eye(6))
gap=s.Rational(3,10)
lg=(2/gap)**2
cw=lg**2*(1+8/gap)
for j in range(3):
    assert sum(abs(z) for z in hermite_inverse[2*j,:])<=cw
    assert sum(abs(z) for z in hermite_inverse[2*j+1,:])<=2*lg**2/ww[j]

# 8. A finite moment perturbation within the proved continuation radius.
true_x=[s.Rational(1,4),s.Rational(3,4)]
true_w=[s.Integer(1),s.Integer(2)]
true_m=[sum(w*a**k for w,a in zip(true_w,true_x)) for k in range(4)]
eta=s.Rational(1,1000000)
perturbed=[true_m[k]+(-1)**k*eta for k in range(4)]
hp=s.Matrix([[perturbed[0],perturbed[1]],[perturbed[1],perturbed[2]]])
coefs=-hp.inv()*s.Matrix(perturbed[2:4])
roots=sorted(s.solve(x*x+coefs[1]*x+coefs[0],x),key=lambda z:float(z))
fitw=s.Matrix([[1,1],roots]).inv()*s.Matrix(perturbed[:2])
for k in range(4):
    eq(sum(fitw[j]*roots[j]**k for j in range(2)),perturbed[k])
local_cw,local_cx=s.Integer(3600),s.Integer(864)
local_radius=min(s.Rational(1,2)/local_cw,s.Rational(1,8)/local_cx)
assert eta<local_radius
weight_errors=[abs(s.N(fitw[j]-true_w[j],40)) for j in range(2)]
node_errors=[abs(s.N(roots[j]-true_x[j],40)) for j in range(2)]
assert max(weight_errors)<float(local_cw*eta)
assert max(node_errors)<float(local_cx*eta)

# 9. High-precision field examples illustrate the analytic bound.
mp.mp.dps=85
def mp_matrix(mat):
    return mp.matrix([[mp.mpf(str(s.N(mat[i,j],90))) for j in range(mat.cols)]
                      for i in range(mat.rows)])
def step_response(mat,t,damping=mp.mpf(1)):
    eigenvalues,eigenvectors=mp.eigsy(mp_matrix(mat))
    total=mp.mpf(0)
    for j in range(mat.rows):
        kval=eigenvalues[j]
        freq=mp.sqrt(kval-damping**2/4)
        f=(1-mp.exp(-damping*t/2)*(mp.cos(freq*t)+damping*mp.sin(freq*t)/(2*freq)))/kval
        total+=eigenvectors[0,j]**2*f
    return 1-mp.mpf(2)*total

examples=[]
for r in (1,2,3):
    for t in map(mp.mpf,('0.1','0.5','1')):
        error=abs(step_response(a4,t)-step_response(a4[:r,:r],t))
        bound=2*t**(4*r+2)/mp.factorial(4*r+2)
        assert error<=bound*(1+mp.mpf('1e-65'))
        examples.append({'r':r,'time':float(t),'absolute_error':float(error),
                         'proved_bound':float(bound),'error_over_bound':float(error/bound)})

print(json.dumps({
 'status':'all resonance-resolution checks passed',
 'exact_groups':8,
 'field_examples_are_consistency_checks':True,
 'maxwell_rank_one_feedback':'exact',
 'internal_wedge_squared':'weighted stiffness variance, exact',
 'two_node_gaussian_example':{'moments_0_through_3':[1,4,17,76],'Delta_2':3},
 'gaussian_jump_certificates':certificates,
 'hermite_inverse':'exact 6-by-6 inverse',
 'local_example':{'moment_error':float(eta),'admissible_radius':float(local_radius),
                  'max_weight_error':float(max(weight_errors)),
                  'weight_bound':float(local_cw*eta),
                  'max_node_error':float(max(node_errors)),
                  'node_bound':float(local_cx*eta)},
 'finite_time_examples':examples,
 'scope':'positive common-damping model; zero-state or matched incremental field bound; compact spectrum'
},indent=2))
