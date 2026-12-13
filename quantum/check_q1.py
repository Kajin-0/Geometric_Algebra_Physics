import sympy as s
I=s.I
one=s.eye(2)
X=s.Matrix([[0,1],[1,0]])
Y=s.Matrix([[0,-I],[I,0]])
Z=s.diag(1,-1)
sig=(X,Y,Z)
count=0
def check(a,b=0):
    global count
    d=a-b
    if isinstance(d,s.MatrixBase):
        assert all(s.simplify(s.expand_complex(x))==0 for x in d),d
    else: assert s.simplify(s.expand_complex(d))==0,d
    count+=1
def v(a):return sum((a[i]*sig[i] for i in range(3)),s.zeros(2))
def P(a):return (one+v(a))/2
A,B,C=[s.Matrix(s.symbols(f'{k}1:4',real=True)) for k in 'abc']
for j in range(3):
 for k in range(3):
    check(sig[j]*sig[k], (one if j==k else s.zeros(2))+I*sum((s.LeviCivita(j,k,l)*sig[l] for l in range(3)),s.zeros(2)))
check(v(A)*v(B),A.dot(B)*one+I*v(A.cross(B)))
check(s.trace(P(A)*P(B)),(1+A.dot(B))/2)
check(s.trace(P(A)*P(B)*P(C)),(1+A.dot(B)+B.dot(C)+C.dot(A)+I*A.dot(B.cross(C)))/4)
check(s.trace(P(A)*P(C)*P(B)),s.conjugate(s.trace(P(A)*P(B)*P(C))))
check(A.dot(B.cross(C))**2,s.det(s.Matrix.hstack(A,B,C).T*s.Matrix.hstack(A,B,C)))
a,b,c,d=s.symbols('a b c d', real=True)
R=a*one+I*(b*X+c*Y+d*Z)
check(R.H*R,(a*a+b*b+c*c+d*d)*one)
up=s.Matrix([1,0]);psi=R*up
check(psi,s.Matrix([a+I*d,-c+I*b]))
alpha=s.symbols('alpha',real=True)
U=s.diag(s.exp(I*alpha),s.exp(-I*alpha))
check(R*U*up,s.exp(I*alpha)*psi)
check(U*Z*U.H,Z)
check(s.trace(psi*psi.H),a*a+b*b+c*c+d*d)
check(R*Z*R.H, 2*psi*psi.H-(a*a+b*b+c*c+d*d)*one)
x,y,z=[s.eye(3)[:,j] for j in range(3)]
check(s.trace(P(z)*P(x)*P(y)),(1+I)/4)
check(s.trace(P(z)*P(x)*P(-y)),(1-I)/4)
for u,w in [(z,x),(x,y),(y,z),(x,-y),(-y,z)]:check(s.trace(P(u)*P(w)),s.Rational(1,2))
# Pauli expectation product and variance for normalized pure states.
check(v(A)**2,A.dot(A)*one)
check(s.trace(P(C)*v(A)),C.dot(A))
# Local section connection and curvature.
th,ph=s.symbols('theta phi',real=True)
N=s.Matrix([s.cos(th/2),s.exp(I*ph)*s.sin(th/2)])
S=s.exp(-I*ph)*N
check((N.H*N)[0],1)
check((S.H*S)[0],1)
An=[s.simplify(-I*(N.H*N.diff(u))[0]) for u in (th,ph)]
As=[s.simplify(-I*(S.H*S.diff(u))[0]) for u in (th,ph)]
check(An[0]);check(An[1],s.sin(th/2)**2)
check(As[0]);check(As[1],An[1]-1)
check(s.diff(An[1],th)-s.diff(An[0],ph),s.sin(th)/2)
check(s.diff(As[1],th)-s.diff(As[0],ph),s.sin(th)/2)
check(s.integrate(s.sin(th)/2,(th,0,s.pi))*2*s.pi,2*s.pi)
# Full SU(2) rotor connection flat, even though its projected component is curved.
R=s.Matrix([[s.cos(th/2),-s.exp(-I*ph)*s.sin(th/2)],[s.exp(I*ph)*s.sin(th/2),s.cos(th/2)]])
check(R.H*R,one)
W=[R.H*R.diff(u) for u in (th,ph)]
check(W[1].diff(th)-W[0].diff(ph)+W[0]*W[1]-W[1]*W[0],s.zeros(2))
check(-I*W[1][0,0],An[1])
check(-I*(W[0]*W[1]-W[1]*W[0])[0,0],-s.sin(th)/2)
print(f'PASS: {count} exact symbolic identities using Pauli matrix representation; no numerical sampling.')
