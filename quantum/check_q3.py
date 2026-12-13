import sympy as s
I=s.I; E=s.eye(2); X=s.Matrix([[0,1],[1,0]]); Y=s.Matrix([[0,-I],[I,0]]); Z=s.diag(1,-1); basis=(X,Y,Z)
count=0
def check(a,b):
    global count
    d=a-b
    vals=list(d) if isinstance(d,s.MatrixBase) else [d]
    assert all(s.simplify(s.expand(s.expand_complex(x)).rewrite(s.exp))==0 for x in vals),d
    count+=1
def v(a):return sum((a[j]*basis[j] for j in range(3)),s.zeros(2))
def P(a):return (E+v(a))/2
a,b,c=[s.Matrix(s.symbols(k+'0:3',real=True)) for k in 'abc']
B=s.trace(P(a)*P(b)*P(c))
check(B,(1+a.dot(b)+b.dot(c)+c.dot(a)+I*a.dot(b.cross(c)))/4)
check(s.trace(P(a)*P(c)*P(b)),s.conjugate(B))
check(a.dot(b.cross(c))**2,s.det(s.Matrix.hstack(a,b,c).T*s.Matrix.hstack(a,b,c)))
x,y,z=[s.eye(3)[:,j] for j in range(3)]
for t in (y,-y):
    check(s.trace(P(z)*P(x)),s.Rational(1,2))
    check(s.trace(P(x)*P(t)),s.Rational(1,2))
    check(s.trace(P(t)*P(z)),s.Rational(1,2))
    check(s.trace(P(z)*P(x)*P(t)),(1+I*t[1])/4)
check(s.trace(P(z)*P(-z)*P(x)),0)
# Pure-state cyclic product, including the sign of successive projections.
u=s.Matrix([1,0]); w=s.Matrix([1,1])/s.sqrt(2); q=s.Matrix([1,I])/s.sqrt(2)
loop=(u*u.H)*(q*q.H)*(w*w.H)*u
check(loop,(1-I)*u/4)
check((loop.H*loop)[0],s.Rational(1,8))
# Explicit smooth section away from poles, phase and metric.
t,p=s.symbols('theta phi',real=True)
psi=s.Matrix([s.cos(t/2),s.exp(I*p)*s.sin(t/2)])
Pp=psi*psi.H
n=s.Matrix([s.sin(t)*s.cos(p),s.sin(t)*s.sin(p),s.cos(t)])
check(Pp,P(n)); check((psi.H*psi)[0],1)
A=[s.simplify(-I*(psi.H*psi.diff(k))[0]) for k in (t,p)]
check(A[0],0);check(A[1],s.sin(t/2)**2)
F=s.diff(A[1],t)-s.diff(A[0],p)
check(F,s.sin(t)/2)
ps=s.exp(-I*p)*psi
check(-I*(ps.H*ps.diff(p))[0],A[1]-1)
check(ps*ps.H,Pp)
check(s.integrate(F,(t,0,s.pi))*2*s.pi,2*s.pi)
check(2*s.pi*A[1],s.pi*(1-s.cos(t)))
# Projected curvature from a noncommuting flat SU(2) form.
R=s.Matrix([[s.cos(t/2),-s.exp(-I*p)*s.sin(t/2)],[s.exp(I*p)*s.sin(t/2),s.cos(t/2)]])
check(R.H*R,E)
Wt,Wp=[R.H*R.diff(k) for k in (t,p)]
C=Wt*Wp-Wp*Wt
check(Wp.diff(t)-Wt.diff(p)+C,s.zeros(2))
check(-I*Wt[0,0],A[0]);check(-I*Wp[0,0],A[1]);check(-I*C[0,0],-F)
check((I*X)*(I*Y)-(I*Y)*(I*X),-2*I*Z)
# Quantum geometric tensor and coordinate-independent geometric identity.
Q=s.Matrix(2,2,lambda j,k:(psi.diff((t,p)[j]).H*(E-Pp)*psi.diff((t,p)[k]))[0])
check(Q[0,0],s.Rational(1,4));check(Q[1,1],s.sin(t)**2/4)
check(Q[0,1],I*s.sin(t)/4);check(Q[1,0],-I*s.sin(t)/4)
check(Q.det(),0)
check(F,n.dot(n.diff(t).cross(n.diff(p)))/2)
check(F**2,4*s.det(s.re(Q)))
print(f'PASS: {count} exact symbolic identities in Pauli representation')
