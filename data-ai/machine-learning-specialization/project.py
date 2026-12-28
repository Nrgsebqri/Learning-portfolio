# Flagship review: run the three specialization projects in their folders.
"""Logistic regression from scratch: gradient descent on synthetic data."""
import numpy as np
rng = np.random.default_rng(42)
X = rng.normal(size=(400, 2)); y = (X[:,0] + 0.8*X[:,1] + rng.normal(scale=0.7, size=400) > 0).astype(int)
Xb = np.c_[np.ones(len(X)), X]; w = np.zeros(3)
for epoch in range(1000):
    p = 1/(1+np.exp(-Xb@w)); grad = Xb.T@(p-y)/len(y); w -= 0.5*grad
    if epoch % 200 == 0:
        loss = -np.mean(y*np.log(p+1e-9)+(1-y)*np.log(1-p+1e-9)); print(f"epoch {epoch} loss {loss:.4f}")
acc = np.mean(((1/(1+np.exp(-Xb@w)))>0.5)==y); print(f"weights {w.round(3)}  accuracy {acc:.3f}")
