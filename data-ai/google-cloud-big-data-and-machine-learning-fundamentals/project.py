"""Two-layer neural network from scratch (NumPy) on a spiral dataset."""
import numpy as np
rng = np.random.default_rng(0)
def spiral(n=300):
    t = np.linspace(0, 3*np.pi, n); X = np.c_[t*np.cos(t), t*np.sin(t)]/10
    X2 = np.c_[t*np.cos(t+np.pi), t*np.sin(t+np.pi)]/10
    return np.vstack([X,X2])+rng.normal(scale=0.05,size=(2*n,2)), np.r_[np.zeros(n),np.ones(n)]
X,y = spiral(); y=y.reshape(-1,1)
W1,b1 = rng.normal(scale=0.5,size=(2,16)), np.zeros(16)
W2,b2 = rng.normal(scale=0.5,size=(16,1)), np.zeros(1)
for epoch in range(3000):
    h = np.tanh(X@W1+b1); p = 1/(1+np.exp(-(h@W2+b2)))
    dz = (p-y)/len(y); dW2 = h.T@dz; db2 = dz.sum(0)
    dh = (dz@W2.T)*(1-h**2); dW1 = X.T@dh; db1 = dh.sum(0)
    for P,d in [(W1,dW1),(b1,db1),(W2,dW2),(b2,db2)]: P -= 0.5*d
print("accuracy", float(np.mean((p>0.5)==y)))
