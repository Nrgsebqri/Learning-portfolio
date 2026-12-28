"""K-means from scratch + tiny collaborative-filtering recommender."""
import numpy as np
rng = np.random.default_rng(1)
centers = np.array([[0,0],[5,5],[0,6]]); X = np.vstack([c+rng.normal(scale=0.6,size=(80,2)) for c in centers])
C = X[rng.choice(len(X),3,replace=False)]
for _ in range(50):
    labels = np.argmin(((X[:,None,:]-C[None])**2).sum(2),axis=1)
    C = np.array([X[labels==k].mean(0) for k in range(3)])
print("cluster sizes", [int((labels==k).sum()) for k in range(3)], "centers", C.round(2).tolist())
R = np.array([[5,3,0,1],[4,0,0,1],[1,1,0,5],[1,0,0,4],[0,1,5,4]],dtype=float)
sim = R@R.T/np.outer(np.linalg.norm(R,axis=1),np.linalg.norm(R,axis=1))
pred = sim@R/np.abs(sim).sum(1,keepdims=True)
print("predicted ratings for user 0:", pred[0].round(2).tolist())
