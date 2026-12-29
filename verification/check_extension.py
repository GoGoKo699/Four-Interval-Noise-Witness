"""Compute the contrast directly from bath amplitudes."""
import numpy as np
from numpy.linalg import norm, eigh
pauli = np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
def op(e):
    return np.einsum("i,ijk->jk",e,pauli)

def test(a,b,e,f,t):
    def u(x,v):
        return np.cos(x)*np.eye(2)-1j*np.sin(x)*op(v)
    v1,v2,v3 = [u(b*s,f) for s in t]
    u1,u2,u3 = [u(a*s,e) for s in t]
    def eig(w):
        return eigh((w.conj().T-w)/(2j))[1]
    p = eig(v1.conj().T@u1)
    r = eig(v3.conj().T@u3)
    A = abs(r.conj().T@u2@v1@p)**2
    B = abs(r.conj().T@v2@v1@p)**2
    if a==b:
        assert np.allclose(A,B,atol=2e-12)
    if min(t)==max(t):
        x,y = a*t[0],b*t[0]
        X = np.sin(x)*np.sin(y)*np.cross(e,f)
        H = np.sin(x)*np.cos(y)*e-np.cos(x)*np.sin(y)*f
        z = -4*(np.cos(x)**2-np.cos(y)**2)*norm(X)**2/(norm(H+X)*norm(H-X))
        assert abs(A[1,1]-B[1,1]-z)<2e-12
    return A[1,1]-B[1,1]

rng = np.random.default_rng(130)
for _ in range(100):
    e,f = rng.normal(size=(2,3))
    e,f = e/norm(e),f/norm(f)
    test(1.,1.,e,f,rng.uniform(.1,2,3))
    test(1.,1.7,e,f,[rng.uniform(.1,1)]*3)
v = test(1.,2.,np.eye(3)[0],np.eye(3)[2],[np.pi/6]*3)
assert abs(v)>.1
print("orthogonal axes, conditional transition contrast",v)
