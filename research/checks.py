"""Deterministic numerical consistency checks; requires NumPy."""
import numpy as np

rng = np.random.default_rng(124)
N = 10000
E, B = rng.normal(size=(2, N, 3))
Z = E + 1j * B
M = np.zeros((N, 4, 4), complex)
M[:, 0, 1:] = Z
M[:, 1:, 0] = Z
for j in range(3):
    M[:, 1:, j + 1] = 1j * np.cross(np.eye(3)[j], Z)
scale = (abs(Z)**2).sum(axis=1)
beta = 2*np.linalg.norm(np.cross(E, B), axis=1)/scale
eigen = np.linalg.eigvalsh(M.conj().transpose(0, 2, 1) @ M)/scale[:, None]
target = np.column_stack([1-beta, 1-beta, 1+beta, 1+beta])
err1 = np.max(abs(eigen-target))
print(f"Modulation spectrum: {N:,} cases; max normalized eigenvalue error {err1:.3e}")
n = rng.normal(size=(2, N, 3))
n /= np.linalg.norm(n, axis=-1, keepdims=True)
e = rng.normal(size=(2, N, 3))
e -= np.sum(e*n, axis=-1, keepdims=True)*n
z = e + 1j*np.cross(n, e)
u = np.sum(e**2, axis=-1)
zz = z.sum(axis=0)
chi = .5*abs(np.sum(zz*zz, axis=-1))
pred = np.sqrt(u[0]*u[1])*(1-np.sum(n[0]*n[1], axis=-1))
err2 = np.max(abs(chi-pred)/u.sum(axis=0))
print(f"Crossing-angle law: {N:,} pairs; max normalized error {err2:.3e}")
assert err1 < 1e-12 and err2 < 1e-12

# Two-probe curvature response: complex cross products, without the factor 2.
rng = np.random.default_rng(125)
z = rng.normal(size=(N, 2, 3)) + 1j*rng.normal(size=(N, 2, 3))
L = np.stack([np.cross(np.eye(3)[j], z).reshape(N, 6) for j in range(3)], axis=-1)
v = np.linalg.eigvalsh(L.conj().transpose(0, 2, 1) @ L)
a, b = np.sum(abs(z)**2, axis=-1).T
d = np.sum(z[:, 0].conj()*z[:, 1], axis=-1)
s = a+b
g = np.sqrt((a-b)**2 + 4*abs(d)**2)
target = np.stack([(s-g)/2, (s+g)/2, s], axis=-1)
err3 = np.max(abs(v-target)/s[:, None])
print(f"Two-probe curvature spectrum: {N:,} pairs; max normalized error {err3:.3e}")
assert err3 < 1e-12
