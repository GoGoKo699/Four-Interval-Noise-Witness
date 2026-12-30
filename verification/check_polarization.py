"""Compute the reset experiments directly, without a Bloch-vector formula."""
from itertools import product
import numpy as np

X = np.array([[0,1],[1,0]],complex)
Y = np.array([[0,-1j],[1j,0]])
Z = np.diag([1,-1])
I = np.eye(2)
def U(axis,angle):
    return np.cos(angle)*I-1j*np.sin(angle)*axis

grid = [.18,.53,1.03]
def signal(r,a,middle):
    rho = (I+r)/2
    best = 0
    for t,u,v in product(grid,repeat=3):
        W,V = U(X,a*t),U(Z,t)
        delta = W@rho@W.conj().T-V@rho@V.conj().T
        if middle:
            Q = U(X,a*u)
            delta=Q@delta@Q.conj().T
        best=max(best, abs(np.trace(U(Z,v).conj().T@U(X,a*v)@delta)))
    return best
for r in [(X-Z)/2,Y/2]:
    assert signal(r,1,False)<1e-12
    assert signal(r,1,True)>1e-3
    assert signal(r,1.3,False)>1e-3
assert signal((X+Z)/2,1,False)>1e-3
assert signal(0*I,1.3,True)<1e-12
# The first interval conditioned Gram matrices for a hidden direction.
rho=(I+Y/2)/2
W=[U(Z,.53),U(X,.53)]
_,vectors=np.linalg.eig(U(Z,1.03).conj().T@U(X,1.03))
for h in vectors.T:
    G=np.array([[h.conj()@a@rho@b.conj().T@h for b in W] for a in W])
    p=G[0,0].real
    z=G[1,0]/p
    q=(1+abs(z))/2
    phase=np.exp(1j*np.angle(z))
    simulated=sum(w*np.outer([1,x],[1,x.conjugate()]) for w,x in
                  [(q,phase),(1-q,-phase)])
    np.testing.assert_allclose(p*simulated,G,rtol=0,atol=1e-12)
print("Reset signals and conditional phase mixtures verified.")
